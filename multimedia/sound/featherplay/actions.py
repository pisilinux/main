#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file http://www.gnu.org/licenses/gpl.txt

from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools
from pisi.actionsapi import get
import os
import multiprocessing
import glob


def setup():
    shelltools.system('cargo fetch')

def build():
    # All this monstrosity just to get it to compile with sandbox.
    fifo = os.path.join(get.workDIR(), "cargo-jobserver.fifo")
    if os.path.exists(fifo):
        os.unlink(fifo)
    os.mkfifo(fifo)

    # Seed the FIFO with (jobs - 1) tokens (e.g. from get.makeJOBS() or
    # os.cpu_count())
    jobs = multiprocessing.cpu_count() or 1
    fd = os.open(fifo, os.O_RDWR | os.O_NONBLOCK)
    try:
        if jobs > 1:
            os.write(fd, b"+" * (jobs - 1))
        shelltools.export("MAKEFLAGS", "--jobserver-auth=fifo:%s" % fifo)
        shelltools.system('cargo build --release --locked -p featherplay')
    finally:
        os.close(fd)
        if os.path.exists(fifo):
            os.unlink(fifo)


def install():
    pisitools.dodir("/usr/bin")
    pisitools.dodir("/usr/share/icons/hicolor/scalable/apps")
    pisitools.dodir("/usr/share/applications")
    pisitools.dodir("/usr/share/metainfo")

    shelltools.system("install -v -m755 " + "target/release/featherplay " + get.installDIR() + "/usr/bin/featherplay")
    shelltools.system("install -v -m644 " + "packaging/linux/dev.candygoogy.featherplay.desktop " + get.installDIR() + "/usr/share/applications/dev.candygoogy.featherplay.desktop")
    # Logic transliterated from featherplay's packaging/linux/build-linux.sh@143-147
    for png in list(glob.glob("target/release/build/featherplay/*/out/hicolor/*.png")):
        n = os.path.splitext(os.path.basename(png))[0]
        pisitools.dodir("/usr/share/icons/hicolor/" + n + "x" + n + "/apps")
        shelltools.system("install -v -m644 " + png + " " + get.installDIR() + "/usr/share/icons/hicolor/" + n + "x" + n + "/apps/dev.candygoogy.featherplay.png")
    shelltools.system("install -v -m644 " + "apps/featherplay/ui/logo/tri-vane.svg " + get.installDIR() + "/usr/share/icons/hicolor/scalable/apps/dev.candygoogy.featherplay.svg")

    pisitools.dodoc("LICENSE*", "README*", "THIRD_PARTY*")
