#!/usr/bin/python

# Copyright: (c) 2025, Your Name <your.email@example.org>
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module

short_description: Create a text file with specified content

version_added: "1.0.0"

description: This module creates a text file on the remote host with specified path and content.

options:
    path:
        description: The path where the file should be created on the remote host.
        required: true
        type: str
    content:
        description: The content to write to the file.
        required: true
        type: str

author:
    - Your Name (@yourGitHubHandle)
'''

EXAMPLES = r'''
# Create a file with content
- name: Create a text file
  my_own_module:
    path: /tmp/test.txt
    content: "Hello, World!"

# Create another file
- name: Create config file
  my_own_module:
    path: /etc/myapp/config.txt
    content: "config=value"
'''

RETURN = r'''
message:
    description: The output message about the operation.
    type: str
    returned: always
    sample: 'File created successfully'
path:
    description: The path where the file was created.
    type: str
    returned: always
    sample: '/tmp/test.txt'
changed:
    description: Whether the file was changed.
    type: bool
    returned: always
    sample: true
'''

from ansible.module_utils.basic import AnsibleModule
import os


def run_module():
    # define available arguments/parameters a user can pass to the module
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True)
    )

    # seed the result dict in the object
    result = dict(
        changed=False,
        message='',
        path=''
    )

    # the AnsibleModule object will be our abstraction working with Ansible
    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    # Extract parameters
    file_path = module.params['path']
    file_content = module.params['content']

    result['path'] = file_path

    # if the user is working with this module in only check mode we do not
    # want to make any changes to the environment, just return the current
    # state with no modifications
    if module.check_mode:
        # Check if file exists and has the same content
        if os.path.exists(file_path):
            try:
                with open(file_path, 'r') as f:
                    existing_content = f.read()
                if existing_content == file_content:
                    result['changed'] = False
                    result['message'] = 'File already exists with the same content'
                else:
                    result['changed'] = True
                    result['message'] = 'File would be updated'
            except Exception as e:
                module.fail_json(msg='Error reading file: %s' % str(e), **result)
        else:
            result['changed'] = True
            result['message'] = 'File would be created'
        module.exit_json(**result)

    # Check if file exists
    file_exists = os.path.exists(file_path)
    
    # If file exists, check if content is different
    if file_exists:
        try:
            with open(file_path, 'r') as f:
                existing_content = f.read()
            
            if existing_content == file_content:
                result['changed'] = False
                result['message'] = 'File already exists with the same content'
                module.exit_json(**result)
        except Exception as e:
            module.fail_json(msg='Error reading existing file: %s' % str(e), **result)

    # Create directory if it doesn't exist
    directory = os.path.dirname(file_path)
    if directory and not os.path.exists(directory):
        try:
            os.makedirs(directory, mode=0o755)
        except Exception as e:
            module.fail_json(msg='Error creating directory %s: %s' % (directory, str(e)), **result)

    # Write content to file
    try:
        with open(file_path, 'w') as f:
            f.write(file_content)
        result['changed'] = True
        if file_exists:
            result['message'] = 'File updated successfully'
        else:
            result['message'] = 'File created successfully'
    except Exception as e:
        module.fail_json(msg='Error writing to file: %s' % str(e), **result)

    # in the event of a successful module execution, you will want to
    # simple AnsibleModule.exit_json(), passing the key/value results
    module.exit_json(**result)


def main():
    run_module()


if __name__ == '__main__':
    main()
