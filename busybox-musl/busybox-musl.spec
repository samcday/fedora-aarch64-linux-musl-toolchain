%global target aarch64-linux-musl

%global debug_package %{nil}
%global __strip %{_bindir}/aarch64-linux-gnu-strip

Name:           busybox-musl
Version:        1.37.0
Release:        1%{?dist}
Summary:        Statically linked BusyBox for the AArch64 musl target
License:        GPL-2.0-only
URL:            http://www.busybox.net
Source0:        http://www.busybox.net/downloads/busybox-%{version}.tar.bz2
Source1:        busybox-musl-static.config
Patch0:         busybox-1.31.1-stime-fix.patch
Patch1:         busybox-1.36.1-no-cbq.patch
Patch2:         busybox-1.37.0-fix-conditional-for-sha1_process_block64_shaNI.patch

BuildRequires:  aarch64-linux-musl-toolchain
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  perl-interpreter

Requires:       aarch64-linux-musl-filesystem

# libbb/hash_md5_sha.c
Provides:       bundled(md5-drepper2)

%description
This package contains a statically linked BusyBox binary built for the
aarch64-linux-musl target using the Fedora-derived cross toolchain.

%prep
%autosetup -n busybox-%{version} -p1

%build
cp %{SOURCE1} .config
yes "" | make oldconfig
unset CFLAGS CXXFLAGS FFLAGS FCFLAGS LDFLAGS LT_SYS_LIBRARY_PATH
%make_build V=1 \
    CC="%{target}-gcc -static" \
    EXTRA_CFLAGS="-g -D_GNU_SOURCE -DSSIZE_MAX=LONG_MAX -DLONG_BIT=64 -DNAME_MAX=255" \
    CFLAGS_busybox="-static" \
    SKIP_STRIP=y

%install
install -D -p -m 0755 busybox_unstripped %{buildroot}%{_prefix}/%{target}/bin/busybox
install -D -p -m 0644 docs/busybox.1 %{buildroot}%{_mandir}/man1/%{name}.1

%files
%license LICENSE
%doc README
%{_prefix}/%{target}/bin/busybox
%{_mandir}/man1/%{name}.1*

%changelog
* Tue Jun 16 2026 Sam Cday <samcday@fedoraproject.org> - 1.37.0-1
- Initial aarch64-linux-musl static BusyBox package
