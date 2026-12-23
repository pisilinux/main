#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file https://www.gnu.org/licenses/gpl-3.0.txt

from pisi.actionsapi import mesontools, cmaketools, pisitools

j = ''.join([
    ' -DCMAKE_BUILD_TYPE="RELEASE"',
    ' -DCMAKE_POLICY_VERSION_MINIMUM=3.5',
    ' -DRELEASE=ON',
    ' -DBUILD_CURL=ON',
    ' -DBUILD_IMLIB2=OFF',
    ' -DBUILD_BUILTIN_CONFIG=OFF',
    ' -B_build -G Ninja -L '
    ])

def setup():
	cmaketools.configure(j)

def build():
	mesontools.build(build_dir="_build")

def install():
	mesontools.install(build_dir="_build")

	pisitools.doman("conky.1")
	pisitools.insinto("/etc/conky", "data/conky.conf")
