Name:		python-deepmerge
Version:	2.1.0
Release:	1
Summary:	A toolset for deeply merging Python dictionaries.
License:	MIT
Group:		Development/Python
URL:		http://deepmerge.readthedocs.io/en/latest/
Source0:	deepmerge-2.1.0.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(setuptools)

%description
A toolset for deeply merging Python dictionaries.

%prep
%setup -q -n deepmerge-2.1.0

%files
%license LICENSE
%doc README.rst
%{python_sitelib}/deepmerge
%{python_sitelib}/deepmerge-2.1.0.dist-info
