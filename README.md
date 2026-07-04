<h1 align="center">
<img src="blockchain/share/pixmaps/commoncoin256.png" alt="CommonCoin" width="150"/>
<br/>
CommonCoin (COM)
</h1>

<p align="center">
  <strong>Owned by Nobody. Open to Everybody.</strong><br/>
  <em>The People's Cryptocurrency</em>
</p>

CommonCoin is a decentralized, peer-to-peer cryptocurrency forked from Dogecoin Core v1.14.9. It maintains all of the robust consensus rules, inflation models, difficulty adjustment algorithms, and the Scrypt mining engine of Dogecoin, while operating as a completely independent network with its own genesis block, seed nodes, address prefixes, and ports.

---

## 🛠 Specifications

| Parameter | Mainnet Value | Testnet Value |
| :--- | :--- | :--- |
| **Block Time** | 1 Minute | 1 Minute |
| **Algorithm** | Scrypt (PoW / AuxPoW) | Scrypt (PoW / AuxPoW) |
| **Block Reward** | 10,000 COM (Flat tail emission) | 10,000 COM |
| **Mainnet Port** | `33555` | `44555` |
| **RPC Port** | `33556` | `44556` |
| **Address Prefix** | `C` (P2PKH byte `28` / `0x1c`) | `n` (P2PKH byte `113` / `0x71`) |
| **AuxPoW Start** | Block `1` (Merge mining ready) | Block `1` |

---

## 📥 Wallet Download & Installation

The official desktop graphical wallet allows you to securely send, receive, and store your CommonCoins.

### 🪟 Windows Wallet (Standalone)
Pre-packaged standalone Windows binaries are located in the [wallets/](wallets/) folder of this repository:
1. Download the contents of the [wallets/](wallets/) folder.
2. Ensure the `platforms/` folder is copied alongside `commoncoin-qt.exe`.
3. Double-click **`commoncoin-qt.exe`** to launch the GUI wallet. No installation is required!

### 🐧 Linux Wallet
1. Download the native Linux archive from the official landing page:
   👉 [Download Linux GUI Wallet](http://140.245.227.221:8081/releases/commoncoin-qt-linux.tar.gz)
2. Extract the tarball:
   ```bash
   tar -xvf commoncoin-qt-linux.tar.gz
   ```
3. Run the wallet:
   ```bash
   ./commoncoin-qt
   ```

---

## 🖥 How to Run a Node

To support the CommonCoin network, you can run a full peer-to-peer node.

### 1. Configure the Daemon
Create your local configuration file (on Windows: `%APPDATA%\CommonCoin\commoncoin.conf`; on Linux: `~/.commoncoin/commoncoin.conf`):
```ini
server=1
listen=1
daemon=1
rpcuser=your_rpc_username
rpcpassword=your_secure_password
rpcport=33556
port=33555

# Bootstrap Seed Nodes
addnode=140.245.227.221:33555
addnode=144.24.158.93:33555
```

### 2. Start the Daemon
* **Windows**: Run `commoncoind.exe` in the console or terminal.
* **Linux**: Start the background process:
  ```bash
  commoncoind
  ```

---

## ⛏ How to Mine CommonCoins

CommonCoin can be mined using Scrypt-compatible mining software (CPUs, GPUs, or ASICs).

### 🏊 Option A: Pool Mining (Recommended)
Connect your mining software to our public stratum pool.

* **Stratum Server URL:** `stratum+tcp://140.245.227.221`
* **Pool Ports:**
  * **`3032`** — Low Difficulty (for CPU / GPU miners)
  * **`3256`** — High Difficulty (for ASIC hardware miners)
* **Username:** Your CommonCoin wallet receiving address (e.g., `CJprvcUBfhfcbDEVVSDmY5ttYie1EBdnzK`)
* **Password:** `x`

#### Example using `cpuminer-multi` (CPU):
```bash
./minerd -a scrypt -o stratum+tcp://140.245.227.221:3032 -u CJprvcUBfhfcbDEVVSDmY5ttYie1EBdnzK -p x
```

#### Example using `cgminer` (GPU/ASIC):
```bash
cgminer --scrypt -o stratum+tcp://140.245.227.221:3256 -u CJprvcUBfhfcbDEVVSDmY5ttYie1EBdnzK -p x
```

### 👤 Option B: Solo Mining
You can mine directly to your local node using `commoncoind` and the built-in JSON-RPC.
1. Enable generation in your `commoncoin.conf` file:
   ```ini
   gen=1
   ```
2. Start the daemon, and it will automatically generate hashes to solve blocks using your local CPU.

---

## 📂 Project Navigation

This repository is organized into distinct functional directories:

* 💻 **[blockchain/](blockchain/)** — Core source code for the node daemon (`commoncoind`), CLI tool (`commoncoin-cli`), and desktop wallet (`commoncoin-qt`).
* 🏊 **[mining-pool/](mining-pool/)** — NOMP (Node Open Mining Pool) configurations, website templates, and stratum ports deployment.
* ☁️ **[infrastructure/](infrastructure/)** — Terraform blueprints and cloud-init files for provisioning cloud VM nodes.
* 📈 **[monitoring/](monitoring/)** — Prometheus telemetry agents and Grafana visualization dashboards.
* 📜 **[scripts/](scripts/)** — Network utilities, automated deployment files, and the genesis block miner.
* 🌐 **[website/](website/)** — Official public portal frontend assets.
* 📁 **[wallets/](wallets/)** — Standalone precompiled Windows binaries.

### 📖 Documentation Links
* [Build Guide](docs/BUILD.md) — How to compile the node, CLI, and GUI wallet on Linux and Windows.
* [Deployment Guide](docs/DEPLOYMENT.md) — Provisioning cloud multi-region nodes.
* [Mining Guide](docs/MINING.md) — Detailed configurations for stratum pools and AuxPoW merge-mining.
* [System Walkthrough](docs/walkthrough.md) — Production network setup details and registry logs.

---

## 📄 License
CommonCoin is released under the terms of the MIT license. See [COPYING](COPYING) or http://opensource.org/licenses/MIT for details.
