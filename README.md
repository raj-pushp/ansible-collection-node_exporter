# raj_pushp.node_exporter Ansible Collection

This collection provides a robust and flexible way to install, configure, and manage the [Prometheus Node Exporter](https://github.com/prometheus/node_exporter). It is designed to be idempotent and supports a variety of modern Linux distributions.

## Supported Platforms

This role has been tested and is known to work on the following operating systems:
-   Ubuntu 20.04, 22.04
-   Debian 11, 12
-   CentOS 7
-   Rocky Linux 8, 9
-   AlmaLinux 9

## Requirements

-   Ansible 2.12 or higher.
-   An internet connection on the target hosts to download the Node Exporter binary.

## Role Variables

Variables are prefixed with `node_exporter_` for clarity.

| Variable                      | Default Value                                               | Description                                                                                                   |
| ----------------------------- | ----------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| `node_exporter_version`       | `1.8.1`                                                     | The version of Node Exporter to install.                                                                      |
| `node_exporter_binary_url`    | (auto-generated)                                            | The full URL to download the Node Exporter binary. You can override this for custom locations.                |
| `node_exporter_web_listen_address` | `:9100`                                                 | The address and port for Node Exporter to listen on.                                                          |
| `node_exporter_system_user`   | `node_exporter`                                             | The system user to run the Node Exporter service.                                                             |
| `node_exporter_system_group`  | `node_exporter`                                             | The system group for the Node Exporter service.                                                               |
| `node_exporter_textfile_collector_path` | `/var/lib/node_exporter/textfile_collector`       | The directory for the textfile collector.                                                                     |
| `node_exporter_enabled_collectors` | `["systemd", "textfile"]`                               | A list of collectors to enable.                                                                               |
| `node_exporter_disabled_collectors` | `[]`                                                    | A list of collectors to disable.                                                                              |
| `node_exporter_extra_opts`    | `""`                                                        | A string of extra command-line options to pass to the Node Exporter executable.                               |

## Example Playbooks

### Basic Installation

Install the latest version of Node Exporter with default settings.

```yaml
- hosts: all
  become: yes
  collections:
    - raj_pushp.node_exporter
  roles:
    - role: node_exporter

Install a Specific Version and Change the Port

- hosts: all
  become: yes
  collections:
    - raj_pushp.node_exporter
  roles:
    - role: node_exporter
      vars:
        node_exporter_version: "1.7.0"
        node_exporter_web_listen_address: ":9101"


Enable a Custom Collector

- hosts: all
  become: yes
  collections:
    - raj_pushp.node_exporter
  roles:
    - role: node_exporter
      vars:
        node_exporter_enabled_collectors:
          - systemd
          - textfile
          - logind

License
Apache-2.0
