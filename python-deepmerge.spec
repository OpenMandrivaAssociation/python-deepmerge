Name:		python-deepmerge
Version:	2.1.0
Release:	2
Summary:	A toolset for deeply merging Python dictionaries.
License:	MIT
Group:		Development/Python
URL:		https://deepmerge.readthedocs.io/en/latest/
Source0:	deepmerge-2.1.0.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(setuptools-scm)

%description
A toolset for deeply merging Python dictionaries.

%prep
%setup -q -n deepmerge-2.1.0

%build -p
# The sdist version is dynamic. Without a git tag, setuptools-scm stamps 0.0.0.
export SETUPTOOLS_SCM_PRETEND_VERSION=%{version}

%files
%license LICENSE
%doc README.rst
%{python_sitelib}/deepmerge
%{python_sitelib}/deepmerge-%{version}.dist-info
