Name:           python3-semantic-version
Version:        2.10.0
Release:        1%{?dist}
Summary:        Utility for working with semantic versions in Python 3
Summary(ru):    Утилита для работы с семантическими версиями в Python 3
License:        BSD-2-Clause
URL:            https://github.com/rbarrois/python-semanticversion
Source0:        https://files.pythonhosted.org/packages/7d/31/f2289ce78b9b473d582568c234e104d2a342fd658cc288a7553d83bb8595/semantic_version-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel

Requires:       python3

%description
semantic_version is a Python library for parsing, comparing, and manipulating semantic versions according to Semantic
Versioning 2.0.0.

%description -l ru
semantic_version — библиотека Python для разбора, сравнения и манипулирования семантическими версиями программного
обеспечения согласно Semantic Versioning 2.0.0.

%prep
%autosetup -n semantic_version-%{version}

%build
%pyproject_wheel

%install
%pyproject_install

# RU: Тесты в исходном spec тянули зависимости через pip, поэтому %check отключён.
# EN: Upstream tests in the original spec pulled dependencies via pip, so %check is disabled.
:

%files
%{python3_sitelib}

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 2.10.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
