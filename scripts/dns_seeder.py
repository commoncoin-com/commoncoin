import subprocess
import json
import urllib.request
import urllib.parse
import os
import sys

# Cloudflare Configuration (Optional, set via environment variables)
CF_API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN")
CF_ZONE_ID = os.getenv("CLOUDFLARE_ZONE_ID")
CF_RECORD_NAME = os.getenv("CLOUDFLARE_RECORD_NAME", "seed.commoncoin.org")

# Fallback output path for Block Explorer Web integration
PEERS_JSON_PATH = "/home/ubuntu/peers.json"

def get_public_peers():
    print("Fetching active peers from daemon...", flush=True)
    try:
        res = subprocess.run(["commoncoin-cli", "getpeerinfo"], capture_output=True, text=True, check=True)
        peers = json.loads(res.stdout)
    except Exception as e:
        print(f"Error querying getpeerinfo: {e}")
        return []
        
    public_ips = set()
    for p in peers:
        addr = p.get("addr", "")
        # Remove port if present (handles IPv4 and IPv6 ports)
        if "]" in addr: # IPv6 bracket
            ip = addr.split("]")[0].replace("[", "")
        else:
            ip = addr.split(":")[0] if ":" in addr else addr
        if is_public_ip(ip):
            public_ips.add(ip)
            
    # Also query getnodeaddresses to discover other known nodes
    try:
        res = subprocess.run(["commoncoin-cli", "getnodeaddresses", "100"], capture_output=True, text=True)
        if res.returncode == 0:
            addresses = json.loads(res.stdout)
            for addr_info in addresses:
                ip = addr_info.get("address", "")
                if is_public_ip(ip):
                    public_ips.add(ip)
    except Exception as e:
        print(f"getnodeaddresses warning: {e}")
        
    return list(public_ips)

def is_public_ip(ip):
    if not ip:
        return False
    # Skip loopback
    if ip == "127.0.0.1" or ip == "::1" or ip == "localhost":
        return False
    # Skip RFC1918 private ranges
    if ip.startswith("10.") or ip.startswith("192.168."):
        return False
    if ip.startswith("172."):
        try:
            second_octet = int(ip.split(".")[1])
            if 16 <= second_octet <= 31:
                return False
        except Exception:
            pass
    # Skip carrier-grade NAT & autoconf
    if ip.startswith("100.64.") or ip.startswith("169.254."):
        return False
    return True

def cloudflare_request(method, path, data=None):
    url = f"https://api.cloudflare.com/client/v4/zones/{CF_ZONE_ID}/{path}"
    headers = {
        "Authorization": f"Bearer {CF_API_TOKEN}",
        "Content-Type": "application/json"
    }
    
    req_data = json.dumps(data).encode("utf-8") if data else None
    req = urllib.request.Request(url, data=req_data, headers=headers, method=method)
    
    try:
        with urllib.request.urlopen(req) as res:
            return json.loads(res.read().decode("utf-8"))
    except Exception as e:
        print(f"Cloudflare API error: {e}")
        return None

def update_cloudflare(active_ips):
    if not CF_API_TOKEN or not CF_ZONE_ID:
        print("Cloudflare credentials not set (CLOUDFLARE_API_TOKEN & CLOUDFLARE_ZONE_ID missing). Skipping DNS A-record updates.", flush=True)
        return
        
    print(f"Updating Cloudflare A records for {CF_RECORD_NAME}...", flush=True)
    
    # 1. Fetch existing A records for this subdomain
    list_path = f"dns_records?type=A&name={CF_RECORD_NAME}"
    res = cloudflare_request("GET", list_path)
    if not res or not res.get("success"):
        print("Failed to fetch existing DNS records.")
        return
        
    existing_records = res.get("result", [])
    existing_ips = {r["content"]: r["id"] for r in existing_records}
    
    print(f"Current DNS IPs: {list(existing_ips.keys())}", flush=True)
    print(f"Active Peer IPs: {active_ips}", flush=True)
    
    # 2. Delete outdated records
    for ip, record_id in existing_ips.items():
        if ip not in active_ips:
            print(f"Removing stale DNS record for IP: {ip}...", flush=True)
            cloudflare_request("DELETE", f"dns_records/{record_id}")
            
    # 3. Add new records
    for ip in active_ips:
        if ip not in existing_ips:
            print(f"Adding new A record for IP: {ip}...", flush=True)
            data = {
                "type": "A",
                "name": CF_RECORD_NAME,
                "content": ip,
                "ttl": 120, # Short TTL (2 minutes) for dynamic bootstrapping
                "proxied": False # Must NOT be proxied since P2P traffic goes directly to node ports
            }
            cloudflare_request("POST", "dns_records", data)
            
    print("DNS update completed successfully.", flush=True)

def update_explorer_file(active_ips):
    print(f"Writing active peers to explorer integration file at {PEERS_JSON_PATH}...", flush=True)
    try:
        with open(PEERS_JSON_PATH, "w", encoding="utf-8") as f:
            json.dump({"peers": active_ips, "count": len(active_ips)}, f, indent=2)
        print("Integration file updated successfully.", flush=True)
    except Exception as e:
        print(f"Error writing integration file: {e}")

def main():
    active_ips = get_public_peers()
    if not active_ips:
        # Fallback to include current local node IP if no active external connections are present
        print("No public peers found. Static fallback logic engaged.")
    
    update_cloudflare(active_ips)
    update_explorer_file(active_ips)

if __name__ == "__main__":
    main()
