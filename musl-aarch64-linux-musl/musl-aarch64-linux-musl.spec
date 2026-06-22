%global target aarch64-linux-musl
%global sysroot %{_prefix}/%{target}/sys-root

%global debug_package %{nil}
%global __strip %{_bindir}/aarch64-linux-gnu-strip

Name:           musl-aarch64-linux-musl
Version:        1.2.6
Release:        1%{?dist}
Summary:        musl libc for the AArch64 cross sysroot
License:        MIT
URL:            https://musl.libc.org
Source0:        %{url}/releases/musl-%{version}.tar.gz

BuildRequires:  gcc-aarch64-linux-gnu
BuildRequires:  binutils-aarch64-linux-gnu
BuildRequires:  make

Requires:       aarch64-linux-musl-filesystem
Requires:       kernel-headers-aarch64-linux-musl

%description
musl libc headers, startup files, static library, and dynamic linker for
the aarch64-linux-musl cross sysroot.

%prep
%autosetup -n musl-%{version}

%build
export CC=aarch64-linux-gnu-gcc
export AR=aarch64-linux-gnu-ar
export RANLIB=aarch64-linux-gnu-ranlib
CFLAGS="-O2 -g" ./configure \
    --target=%{target} \
    --prefix=%{_prefix} \
    --libdir=%{_prefix}/lib \
    --includedir=%{_prefix}/include \
    --syslibdir=/lib
%make_build

%install
%make_install DESTDIR=%{buildroot}%{sysroot}
mkdir -p %{buildroot}%{sysroot}/lib
ln -sf ../usr/lib/libc.so %{buildroot}%{sysroot}/lib/ld-musl-aarch64.so.1
mkdir -p %{buildroot}%{sysroot}/etc
cat > %{buildroot}%{sysroot}/etc/ld-musl-aarch64.path <<EOF
/lib
/usr/lib
EOF

%files
%license COPYRIGHT
%doc README WHATSNEW
%config(noreplace) %{sysroot}/etc/ld-musl-aarch64.path
%{sysroot}/lib/ld-musl-aarch64.so.1
%{sysroot}/usr/include/*
%{sysroot}/usr/lib/*.a
%{sysroot}/usr/lib/*.o
%{sysroot}/usr/lib/*.so

%changelog
* Tue Jun 16 2026 Sam Cday <samcday@fedoraproject.org> - 1.2.6-1
- Initial package
