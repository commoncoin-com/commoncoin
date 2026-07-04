import sys
import time
import subprocess
import json

def call_cli(cmd_list):
    full_cmd = ["commoncoin-cli", "-conf=/home/ubuntu/.commoncoin/commoncoin.conf"]
    full_cmd.extend(cmd_list)
    res = subprocess.run(full_cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise Exception(f"RPC error: {res.stderr.strip()}")
    return res.stdout.strip()

def main():
    if len(sys.argv) < 2:
        print("Usage: python mine_to_address.py <address>")
        sys.exit(1)
        
    address = sys.argv[1]
    print(f"Starting mining to address: {address}", flush=True)
    
    while True:
        try:
            print("Mining 1 block...", end="", flush=True)
            # Mine a single block with a high max tries to guarantee it gets solved
            res_str = call_cli(["generatetoaddress", "1", address, "10000000"])
            hashes = json.loads(res_str)
            print(f" SUCCESS! Block hash: {hashes[0]}", flush=True)
            # Sleep for 60 seconds to maintain the target 1-minute block time
            time.sleep(60)
        except KeyboardInterrupt:
            print("\nMining stopped.")
            break
        except Exception as e:
            print(f" Error: {e}", flush=True)
            time.sleep(10)

if __name__ == "__main__":
    main()
