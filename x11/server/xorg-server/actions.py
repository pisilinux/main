#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file http://www.gnu.org/licenses/gpl.txt

from pisi.actionsapi import pisitools
from pisi.actionsapi import mesontools
from pisi.actionsapi import shelltools
from pisi.actionsapi import get

def setup():
    mesontools.configure("-Dxorg=true \
                          -Dxvfb=true \
                          -Dxnest=true \
                          -Dxephyr=true \
                          -Dglamor=true \
                          -Dsuid_wrapper=true \
                          -Dipv6=true \
                          -Dxcsecurity=true \
                          -Ddri2=true \
                          -Ddri3=true \
                          -Ddrm=true \
                          -Dudev=true \
                          -Dudev_kms=true \
                          -Dhal=false \
                          -Dsystemd_logind=false \
                          -Dsystemd_notify=false \
                          -Dxselinux=false \
                          -Ddtrace=false \
                          -Ddocs=false \
                          -Ddevel-docs=false \
                          -Dint10=x86emu \
                          -Dxkb_dir=/usr/share/X11/xkb \
                          -Dxkb_output_dir=/var/lib/xkb \
                          -Dserverconfigdir=/etc/X11 \
                          -Dfontrootdir=/usr/share/fonts \
                          -Ddefault_font_path=catalogue:/etc/X11/fontpath.d,built-ins \
                          -Dmodule_dir=/usr/lib/xorg/modules \
                          -Dvendor_name=PisiLinux \
                          -Dvendor_name_short='Pisi GNU/Linux Community' \
                          -Dbuilder_string='Package: %s'" % get.srcTAG())

    # -Dxf86bigfont=true \
                                  # -Dxf86-input-inputtest=false \

def build():
    mesontools.build()

def install():
    mesontools.install()

    pisitools.dodir("/etc/X11/fontpath.d")
    pisitools.dodir("/etc/X11/xorg.conf.d")
    pisitools.dodir("/usr/share/X11/pci")
    pisitools.dodir("/usr/share/X11/xorg.conf.d")

    # Meson ile protocol.txt ve Xserver man sayfası farklı yollara kurulabilir
    # pisitools.remove("/usr/share/xorg/protocol.txt")
    pisitools.remove("/usr/share/man/man1/Xserver.1")

    shelltools.copy("%s/etc/X11/protocol.txt" % get.installDIR(), "%s/usr/lib/xorg/protocol.txt" % get.installDIR())
    pisitools.remove("/etc/X11/protocol.txt")

    # Boş log dizinini kaldır
    # pisitools.removeDir("/var/log")

    pisitools.dodoc("COPYING", "README*")
