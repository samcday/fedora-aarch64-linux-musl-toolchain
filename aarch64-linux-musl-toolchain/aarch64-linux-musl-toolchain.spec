Name:           aarch64-linux-musl-toolchain
Version:        1
Release:        1%{?dist}
Summary:        AArch64 musl cross toolchain meta package
License:        MIT
BuildArch:      noarch

Requires:       aarch64-linux-musl-filesystem
Requires:       binutils-aarch64-linux-musl
Requires:       kernel-headers-aarch64-linux-musl
Requires:       musl-aarch64-linux-musl
Requires:       gcc-aarch64-linux-musl

%description
Meta package that installs the AArch64 musl cross C toolchain.

%prep

%build

%install
:

%files

%changelog
* Tue Jun 16 2026 Sam Cday <samcday@fedoraproject.org> - 1-1
- Initial package
