%global target aarch64-linux-musl
%global sysroot %{_prefix}/%{target}/sys-root

Name:           kernel-headers-aarch64-linux-musl
Version:        6.12
Release:        1%{?dist}
Summary:        Linux UAPI headers for the AArch64 musl cross sysroot
License:        GPL-2.0-only WITH Linux-syscall-note
URL:            https://www.kernel.org/
Source0:        https://cdn.kernel.org/pub/linux/kernel/v6.x/linux-%{version}.tar.xz
BuildArch:      noarch

BuildRequires:  make
BuildRequires:  gcc
BuildRequires:  perl-interpreter
BuildRequires:  rsync

Requires:       aarch64-linux-musl-filesystem

%description
Linux UAPI headers installed into the aarch64-linux-musl cross sysroot.

%prep
%autosetup -n linux-%{version}

%build
make ARCH=arm64 headers

%install
make ARCH=arm64 INSTALL_HDR_PATH=%{buildroot}%{sysroot}/usr headers_install
find %{buildroot}%{sysroot}/usr/include \( -name .install -o -name '..install.cmd' \) -delete

%files
%{sysroot}/usr/include/*

%changelog
* Tue Jun 16 2026 Sam Cday <samcday@fedoraproject.org> - 6.12-1
- Initial package
