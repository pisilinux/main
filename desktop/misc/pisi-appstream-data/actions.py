#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file http://www.gnu.org/licenses/gpl.txt

from pisi.actionsapi import get
from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools


def build():
    if shelltools.isFile("pisi-1.xml.gz"):
        shelltools.system("appstreamcli convert pisi-1.xml.gz pisi-1.yml.gz")


def install():
    install_dir = get.installDIR()
    yaml_dir = "%s/var/lib/swcatalog/yaml" % install_dir
    icons_root = "%s/var/lib/swcatalog/icons" % install_dir
    icons_pisi = "%s/pisi" % icons_root

    pisitools.dodir("/var/lib/swcatalog/yaml")
    pisitools.dodir("/var/lib/swcatalog/icons")

    # 1. DEP-11 YAML kataloğu
    shelltools.system("install -m 0644 pisi-1.yml.gz %s/pisi-1.yml.gz" % yaml_dir)

    # 2. Simge arşivi (pisi-1-icons.tar.gz -> icons/pisi/{64x64,128x128})
    shelltools.system("mkdir -p %s" % icons_pisi)
    if shelltools.isFile("pisi-1-icons.tar.gz"):
        shelltools.system("tar -xf pisi-1-icons.tar.gz -C %s" % icons_pisi)
        # Tarball içinde pisi-1/ alt klasörü varsa içeriğini yukarı taşı
        if shelltools.isDirectory("%s/pisi-1" % icons_pisi):
            shelltools.system("mv %s/pisi-1/* %s/ && rmdir %s/pisi-1" % (icons_pisi, icons_pisi, icons_pisi))
    elif shelltools.isDirectory("pisi-1"):
        shelltools.copytree("pisi-1", icons_pisi)

    # İzinleri normalize et
    shelltools.system("chmod 0755 %s/var/lib/swcatalog %s %s %s" % (install_dir, yaml_dir, icons_root, icons_pisi))
    shelltools.system("find %s -type d -exec chmod 0755 {} +" % icons_pisi)
    shelltools.system("find %s -type f -exec chmod 0644 {} +" % icons_pisi)