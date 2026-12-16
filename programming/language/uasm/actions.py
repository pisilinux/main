#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file https://www.gnu.org/licenses/gpl-3.0.txt

from pisi.actionsapi import autotools
from pisi.actionsapi import pisitools
from pisi.actionsapi import get

def build():
    autotools.make('-f Makefile-Linux-GCC-64.mak CC="%s" CFLAGS="%s" LDFLAGS="%s"' % (get.CC(), get.CFLAGS(), get.LDFLAGS()))

def install():
    pisitools.dobin("GccUnixR/uasm")
    pisitools.dodoc("*.txt", "README.md", "Doc/*.txt")
    pisitools.insinto("/usr/share/doc/uasm", "uasm262_ext.pdf", "uasm_extended_guide_v2.62.pdf")
