#!/usr/bin/python
# -*- coding: utf-8 -*-
# Licensed under the GNU General Public License, version 3.
# See the file http://www.gnu.org/copyleft/gpl.txt

from pisi.actionsapi import cmaketools
from pisi.actionsapi import get

def setup():
    cmaketools.configure("-DCMAKE_BUILD_TYPE=Release \
                          -DBUILD_FLASHFETCH=OFF \
                          -DBUILD_TESTS=ON \
                          -DENABLE_RPM=OFF \
                          -DENABLE_IMAGEMAGICK6=OFF \
                          -DENABLE_IMAGEMAGICK7=ON \
                          -DENABLE_SYSTEM_YYJSON=OFF \
                          -DENABLE_EET=OFF \
                          -DPACKAGES_REMOVE_DISABLED=ON \
                          -DPACKAGES_DISABLE_APK=ON \
                          -DPACKAGES_DISABLE_DPKG=ON \
                          -DPACKAGES_DISABLE_EMERGE=ON \
                          -DPACKAGES_DISABLE_EOPKG=ON \
                          -DPACKAGES_DISABLE_GUIX=ON \
                          -DPACKAGES_DISABLE_LINGLONG=ON \
                          -DPACKAGES_DISABLE_LPKG=ON \
                          -DPACKAGES_DISABLE_LPKGBUILD=ON \
                          -DPACKAGES_DISABLE_OPKG=ON \
                          -DPACKAGES_DISABLE_PACSTALL=ON \
                          -DPACKAGES_DISABLE_PALUDIS=ON \
                          -DPACKAGES_DISABLE_PKG=ON \
                          -DPACKAGES_DISABLE_PKGTOOL=ON \
                          -DPACKAGES_DISABLE_RPM=ON \
                          -DPACKAGES_DISABLE_SORCERY=ON \
                          -DPACKAGES_DISABLE_XBPS=ON")

def build():
    cmaketools.make()

def check():
    cmaketools.make("test")

def install():
    cmaketools.rawInstall("DESTDIR=%s" % get.installDIR())
