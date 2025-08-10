#!/usr/bin/python

from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

from ansible.errors import AnsibleFilterError
from distutils.version import LooseVersion

def version_sort(version_list):
    """
    Sorts a list of version strings using distutils.version.LooseVersion.
    """
    if not isinstance(version_list, list):
        raise AnsibleFilterError("The version_sort filter expects a list, but got a %s" % type(version_list))

    try:
        sorted_list = sorted(version_list, key=LooseVersion)
        return sorted_list
    except Exception as e:
        raise AnsibleFilterError("Failed to sort versions: %s" % str(e))


class FilterModule(object):
    """
    Defines the custom filter plugin.
    """
    def filters(self):
        return {
            'version_sort': version_sort,
        }