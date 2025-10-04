# Ansible Collection - my_own_namespace.yandex_cloud_elk

This collection contains custom Ansible module and role for creating files on remote hosts.

## Description

This collection provides:
- **my_own_module**: A custom Ansible module for creating text files with specified content
- **create_file role**: A role that uses the my_own_module to create files

## Installation

```bash
ansible-galaxy collection install my_own_namespace.yandex_cloud_elk
```

Or install from a local tar.gz file:

```bash
ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz
```

## Modules

### my_own_module

Creates a text file on the remote host with specified path and content.

#### Parameters

- `path` (required, str): The path where the file should be created
- `content` (required, str): The content to write to the file

#### Example

```yaml
- name: Create a file
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/myfile.txt
    content: "Hello, World!"
```

## Roles

### create_file

A role that creates a file using the my_own_module.

#### Default Variables

- `create_file_path`: /tmp/default_file.txt
- `create_file_content`: "Default content for the file"

#### Example Playbook

```yaml
---
- name: Use create_file role
  hosts: localhost
  roles:
    - role: my_own_namespace.yandex_cloud_elk.create_file
      create_file_path: /tmp/myfile.txt
      create_file_content: "Custom content"
```

## License

GPL-2.0-or-later

## Author

Netology Student
