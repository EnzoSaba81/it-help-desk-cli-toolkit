# IT Help Desk CLI Toolkit

Command-line tool that runs basic network checks to help diagnose common connection problems.

> **Status:** version 1 complete. See the roadmap for next steps.

## Features

- Shows the hostname and operating system.
- Shows the local IP address.
- Resolves a domain name to check that DNS is working.
- Pings a host to check connectivity.
- Lets you choose the domain and host from the command line.
- Prints a diagnostic report based on the results.

Tested on Linux and Windows. On Windows, the local IP address may still be shown after disconnecting from Wi-Fi. If a VPN or virtual adapter is active, its IP address may be shown instead.

## Requirements

- Python 3
- The `ping` command available on the system

No external Python libraries are needed to run the tool.

## Usage

```bash
git clone https://github.com/EnzoSaba81/it-help-desk-cli-toolkit.git
cd it-help-desk-cli-toolkit
python network.py
```

Optional arguments:

| Option | Description | Default |
|---|---|---|
| `--domain` | Domain to resolve | `google.com` |
| `--host` | Host to ping | `8.8.8.8` |

```bash
python network.py --domain example.com --host 1.1.1.1
```

Example output (values will vary):

```text
Hostname: my-pc
Operating System: Linux
Local IP address: 192.168.1.10
IP address of google.com: 142.250.0.100
8.8.8.8 is reachable
Diagnostic report: Network connection is available and the domain can be resolved
```

## How to Read the Results

| Result | Possible cause |
|---|---|
| No local IP address | The computer is not connected to a network |
| Host reachable, but domain not resolved | DNS problem or misspelled domain |
| Local IP found, but host not reachable | Wi-Fi, router, internet or firewall problem |

## Running the Tests

The tests use [pytest](https://docs.pytest.org/) and do not need an internet connection.

```bash
pip install pytest
pytest
```

## Roadmap

- [ ] Show all network adapters and their IP addresses

## Author

**Enzo Saba**, Computer Science student at Universidad de la República (Udelar).

- GitHub: [@EnzoSaba81](https://github.com/EnzoSaba81)