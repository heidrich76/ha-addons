# Changelog

# 0.2.4

- Updated dev container to `devcontainer:6-apps`
- Updated build pipeline
- Use base `base:3.23` as long as GUI is running under Python 3.12
- Fix Ingres base path in newer HA versions

# 0.2.3

- Opened port `54443` again for WebDAV access
- Reintroduced `root_path`argument for Ingress
- Added warning message for calling `mega-sync` too quickly
- Bumped megacmd-gui to `v0.2.1`

# 0.2.2

- Open Port 58080 for NiceGUI (as Ingress is currently not working with NiceGUI 3.10)

# 0.2.1

- Removed tmux
- Migrated to new base image

# 0.2.0

- Updated dependencies
- Bumped megacmd-gui to `v0.2.0`

# 0.1.12

- Bumped megacmd-gui to `v0.1.10`
- Reverted NiceGUI back to `2.20.0` because of refresh bug

## 0.1.11

- Correct bug removing cloud sync debris
- Bumped megacmd-gui to `v0.1.9`
- Bumped megacmd to `v2.1.1b4`
- Updated to latest base image

## 0.1.10

- Fixed tmux issue accessing default PTY

## 0.1.9

- Updated megacmd-gui to `v0.1.8`
- Fixed tmux issue

## 0.1.8

- Updated megacmd-gui to `v0.1.7`

## 0.1.7

- Updated megacmd-gui to `v0.1.6`

## 0.1.6

- Updated megacmd-gui to `v0.1.5`

## 0.1.5

- Added initial NiceGUI interface instead of ttyd

## 0.1.4

- Use apk instead of `tar.gz`
- Corrected logo and icon files

## 0.1.3

- Corrected calculation and deletion of local debris folders
- Improved description

## 0.1.2

- Initial testing release
