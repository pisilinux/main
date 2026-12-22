#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file https://www.gnu.org/licenses/gpl-3.0.txt

from pisi.actionsapi import autotools
from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools
from pisi.actionsapi import get

WorkDir = "."

def build():
    pisitools.dosed("CPP/7zip/7zip_gcc.mak", "-Werror", "")

    autotools.make('-C CPP/7zip/Bundles/Alone -f ../../cmpl_gcc.mak PLATFORM=x64 IS_X64=1 MY_ASM=uasm USE_ASM=1 LFLAGS_STRIP= CC="%s %s %s" CXX="%s %s %s"' % (get.CC(), get.CFLAGS(), get.LDFLAGS(), get.CXX(), get.CXXFLAGS(), get.LDFLAGS()))
    autotools.make('-C CPP/7zip/Bundles/Alone7z -f ../../cmpl_gcc.mak PLATFORM=x64 IS_X64=1 MY_ASM=uasm USE_ASM=1 LFLAGS_STRIP= CC="%s %s %s" CXX="%s %s %s"' % (get.CC(), get.CFLAGS(), get.LDFLAGS(), get.CXX(), get.CXXFLAGS(), get.LDFLAGS()))
    autotools.make('-C CPP/7zip/Bundles/Alone2 -f ../../cmpl_gcc.mak PLATFORM=x64 IS_X64=1 MY_ASM=uasm USE_ASM=1 LFLAGS_STRIP= CC="%s %s %s" CXX="%s %s %s"' % (get.CC(), get.CFLAGS(), get.LDFLAGS(), get.CXX(), get.CXXFLAGS(), get.LDFLAGS()))
    autotools.make('-C CPP/7zip/Bundles/Format7zF -f ../../cmpl_gcc.mak PLATFORM=x64 IS_X64=1 MY_ASM=uasm USE_ASM=1 LFLAGS_STRIP= CC="%s %s %s" CXX="%s %s %s"' % (get.CC(), get.CFLAGS(), get.LDFLAGS(), get.CXX(), get.CXXFLAGS(), get.LDFLAGS()))
    autotools.make('-C CPP/7zip/Bundles/SFXCon -f ../../cmpl_gcc.mak PLATFORM=x64 IS_X64=1 MY_ASM=uasm USE_ASM=1 LFLAGS_STRIP= CC="%s %s %s" CXX="%s %s %s"' % (get.CC(), get.CFLAGS(), get.LDFLAGS(), get.CXX(), get.CXXFLAGS(), get.LDFLAGS()))
    autotools.make('-C CPP/7zip/UI/Console -f ../../cmpl_gcc.mak PLATFORM=x64 IS_X64=1 MY_ASM=uasm USE_ASM=1 LOCAL_FLAGS="-DZ7_EXTERNAL_CODECS" LFLAGS_STRIP= CC="%s %s %s" CXX="%s %s %s"' % (get.CC(), get.CFLAGS(), get.LDFLAGS(), get.CXX(), get.CXXFLAGS(), get.LDFLAGS()))

def install():
    pisitools.insinto("/usr/lib/7zip", "CPP/7zip/Bundles/Alone/b/g/7za")
    pisitools.insinto("/usr/lib/7zip", "CPP/7zip/Bundles/Alone7z/b/g/7zr")
    pisitools.insinto("/usr/lib/7zip", "CPP/7zip/Bundles/Alone2/b/g/7zz")
    pisitools.insinto("/usr/lib/7zip", "CPP/7zip/Bundles/Format7zF/b/g/7z.so")
    pisitools.insinto("/usr/lib/7zip", "CPP/7zip/UI/Console/b/g/7z")

    pisitools.doexe("CPP/7zip/Bundles/SFXCon/b/g/7zCon", "/usr/lib/7zip")
    pisitools.rename("/usr/lib/7zip/7zCon", "7zCon.sfx")

    pisitools.dodir("/usr/bin")
    for prog in ["7z", "7za", "7zr", "7zz"]:
        shelltools.echo("%s/usr/bin/%s" % (get.installDIR(), prog), '#!/bin/sh\nexec /usr/lib/7zip/%s "$@"' % prog)
        shelltools.chmod("%s/usr/bin/%s" % (get.installDIR(), prog), 0755)

    pisitools.dodoc("DOC/License.txt", "DOC/unRarLicense.txt", "DOC/readme.txt", "DOC/src-history.txt")
