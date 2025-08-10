#!/usr/bin/python

from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

import os
import re

from ansible.module_utils.basic import AnsibleModule

DOCUMENTATION = r'''
---
module: node_exporter_info
short_description: Gathers information about the installed Prometheus Node Exporter instance.
version_added: "1.0.0"
description:
    - This module checks for the existence of the `node_exporter` binary in common paths.
    - If found, it executes the binary with the `--version` flag to retrieve its version.
author:
    - Pushp Raj
'''

EXAMPLES = r'''
- name: Get Node Exporter info
  raj_pushp.node_exporter.node_exporter_info:
  register: node_exporter_facts

- name: Display Node Exporter version
  ansible.builtin.debug:
    var: node_exporter_facts.version
'''

RETURN = r'''
found:
    description: A boolean indicating if the node_exporter binary was found.
    type: bool
    returned: always
    sample: true
path:
    description: The full path to the node_exporter binary.
    type: str
    returned: when found
    sample: "/usr/local/bin/node_exporter"
version:
    description: The parsed version of the node_exporter binary.
    type: str
    returned: when found
    sample: "1.8.2"
raw_output:
    description: The raw combined stdout and stderr from the 'node_exporter --version' command.
    type: str
    returned: always
    sample: "node_exporter, version 1.8.2 (branch: HEAD...)"
'''

def main():
    module = AnsibleModule(
        argument_spec=dict(),
        supports_check_mode=True
    )

    result = {
        'found': False,
        'changed': False,
        'version': 'unknown',
        'raw_output': 'not run',
    }

    # Common paths where the binary might be installed
    search_paths = ['/usr/local/bin', '/usr/bin', '/bin']
    binary_path = module.get_bin_path('node_exporter', required=False, opt_dirs=search_paths)

    if not binary_path:
        module.exit_json(**result)

    result['found'] = True
    result['path'] = binary_path

    # Get version information
    rc, out, err = module.run_command([binary_path, '--version'])

    if rc != 0:
        module.fail_json(msg=f"Failed to get node_exporter version: {err}")

    # Combine stdout and stderr
    combined_output = f"{out}{err}"
    result['raw_output'] = combined_output # Capture the raw output

    # Attempt to parse the version from the combined output
    if combined_output.strip():
        first_line = combined_output.strip().splitlines()[0]
        match = re.search(r'version ([^\s]+)', first_line)
        if match:
            result['version'] = match.group(1)
        else:
            result['version'] = 'unknown (parsing failed)'
    else:
        result['version'] = 'unknown (no output from command)'


    module.exit_json(**result)


if __name__ == '__main__':
    main()