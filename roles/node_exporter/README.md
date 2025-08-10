# Role: node_exporter

This role installs and configures the Prometheus Node Exporter on Debian and RedHat-based systems.

It is designed to be used within the `raj_pushp.node_exporter` collection. For more detailed information about the collection, please see the main [collection documentation](../../../README.md).

## Role Variables

The following variables can be used to customize the installation:

| Variable                           | Default Value                                         | Description                                                                 |
| ---------------------------------- | ----------------------------------------------------- | --------------------------------------------------------------------------- |
| `node_exporter_version`            | `1.8.1`                                               | The version of Node Exporter to install.                                    |
| `node_exporter_web_listen_address` | `:9100`                                               | The address and port for Node Exporter to listen on.                        |
| `node_exporter_system_user`        | `node_exporter`                                       | The system user to run the Node Exporter service.                           |
| `node_exporter_system_group`       | `node_exporter`                                       | The system group for the Node Exporter service.                             |
| `node_exporter_textfile_collector_path` | `/var/lib/node_exporter/textfile_collector`       | The directory for the textfile collector.                                   |
| `node_exporter_enabled_collectors` | `["systemd", "textfile"]`                             | A list of collectors to enable.                                             |
| `node_exporter_disabled_collectors`| `[]`                                                  | A list of collectors to disable.                                            |
| `node_exporter_extra_opts`         | `""`                                                  | A string of extra command-line options to pass to the executable.           |

## Example Playbook

```yaml
- hosts: all
  become: yes
  collections:
    - raj_pushp.node_exporter
  roles:
    - role: node_exporter
      vars:
        node_exporter_version: "1.7.0"
        node_exporter_web_listen_address: ":9101"