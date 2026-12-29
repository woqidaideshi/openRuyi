# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Yafen Fang <yafen@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           tpm2-tools
Version:        5.8
Release:        %autorelease
Summary:        Trusted Platform Module 2.0 tools based on tpm2-tss
License:        BSD-3-Clause
URL:            https://github.com/tpm2-software/tpm2-tools
#!RemoteAsset:  sha256:1cb73185cae814b4e15c7c2d0b22642d640faf48775f4156a1fd92edf84bef73
Source0:        %{url}/releases/download/%{version}/tpm2-tools-%{version}.tar.gz
BuildSystem:    autotools

Patch0001:      0001-lib-object-include-openssl-err.h.patch

BuildOption(conf):  --disable-static
BuildOption(conf):  --disable-silent-rules

BuildRequires:  make
BuildRequires:  gcc-c++
BuildRequires:  libtool
BuildRequires:  pkgconfig(bash-completion)
BuildRequires:  pkgconfig(efivar)
BuildRequires:  pkgconfig(libcrypto)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(tss2-esys)
BuildRequires:  pkgconfig(tss2-mu)
BuildRequires:  pkgconfig(tss2-rc)
BuildRequires:  pkgconfig(tss2-sys)
BuildRequires:  pkgconfig(tss2-tctildr)
BuildRequires:  pkgconfig(tss2-fapi)

Requires:       tpm2-tss

%description
The package provides the Trusted Platform Module (TPM 2.0) tools based on
tpm2-tss.

# skip tests as pandoc is not packaged.
%check

%files
%doc docs/README.md docs/CHANGELOG.md
%license docs/LICENSE
%{_bindir}/tpm2
%{_bindir}/tpm2_*
%{_bindir}/tss2
%{_bindir}/tss2_*
%{_datadir}/bash-completion/completions/tpm2*
%{_datadir}/bash-completion/completions/tss2*
%{_mandir}/man1/tpm2_*.1.gz
%{_mandir}/man1/tpm2.1.gz
%{_mandir}/man1/tss2_*.1.gz

%changelog
%autochangelog
