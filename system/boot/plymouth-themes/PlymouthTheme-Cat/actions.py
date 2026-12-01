#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file https://www.gnu.org/licenses/gpl-3.0.txt

from pisi.actionsapi import get
from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools

THEME_DIR = "/usr/share/plymouth/themes/PlymouthTheme-Cat"


def setup():
   pass

def install():
    pisitools.dodir(THEME_DIR)

    # Depo kökündeki tema dosyalarını hedef dizine kopyalar
    for item in shelltools.ls("."):
        if item not in ("README.md", "LICENSE", "pspec.xml", "actions.py"):
            pisitools.insinto(THEME_DIR, item)

    if shelltools.isFile("README.md"):
        pisitools.dodoc("README.md")
    if shelltools.isFile("LICENSE"):
        pisitools.dodoc("LICENSE")
