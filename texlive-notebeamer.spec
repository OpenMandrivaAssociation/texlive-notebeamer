%global tl_name notebeamer
%global tl_revision 77682

Name:		texlive-%{tl_name}
Epoch:		1
Version:	4.6A
Release:	%{tl_revision}.1
Summary:	A template for printing presentations on notepaper
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/notebeamer
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/notebeamer.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/notebeamer.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/notebeamer.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides an easy way to input slides on note pages quickly,
developed by expl3 based on TikZ and l3graphics.

