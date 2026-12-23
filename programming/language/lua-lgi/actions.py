#!/usr/bin/python
# -*- coding: utf-8 -*-

import os
import shutil

from pisi.actionsapi import shelltools
from pisi.actionsapi import pisitools
from pisi.actionsapi import get

WorkDir = "lgi-0.9.2"


def setup():
    # Pisi, pspec.xml'deki <Patches> bölümündeki yamaları setup()'tan önce uygular.
    # Yamalar uygulandıktan sonra lua51/53/54 için kaynak ağacının kopyalarını oluştur.
    parent = os.path.dirname(os.getcwd())
    base = os.path.basename(os.getcwd())
    for suffix in ("-51", "-52", "-54"):
        dest = os.path.join(parent, base + suffix)
        if not os.path.exists(dest):
            shutil.copytree(os.getcwd(), dest)


def build():
    cflags = get.CFLAGS()
    shelltools.system("CFLAGS='%s -I/usr/include' make all" % cflags)
    shelltools.system("CFLAGS='%s -I/usr/include/lua5.1' make -C ../lgi-0.9.2-51 all" % cflags)
    shelltools.system("CFLAGS='%s -I/usr/include/lua5.2' make -C ../lgi-0.9.2-52 all" % cflags)
    shelltools.system("CFLAGS='%s -I/usr/include/lua5.4' make -C ../lgi-0.9.2-54 all" % cflags)


def check():
    # Arch PKGBUILD'de testler yorumlu; atlanıyor.
    pass


def install():
    install_dir = get.installDIR()
    cflags = get.CFLAGS()

    # Varsayılan Lua (logda -I/usr/include ile derlenen, Arch'ta 5.5 yolu)
    shelltools.system(
        "CFLAGS='%s -I/usr/include' make "
        "LUA_LIBDIR=/usr/lib/lua/5.5 "
        "LUA_SHAREDIR=/usr/share/lua/5.5 "
        "DESTDIR='%s/' install" % (cflags, install_dir)
    )

    # Lua 5.1
    shelltools.system(
        "cd ../lgi-0.9.2-51 && CFLAGS='%s -I/usr/include/lua5.1' make "
        "LUA_LIBDIR=/usr/lib/lua/5.1 "
        "LUA_SHAREDIR=/usr/share/lua/5.1 "
        "DESTDIR='%s/' install" % (cflags, install_dir)
    )

    # Lua 5.3
    shelltools.system(
        "cd ../lgi-0.9.2-52 && CFLAGS='%s -I/usr/include/lua5.2' make "
        "LUA_LIBDIR=/usr/lib/lua/5.2 "
        "LUA_SHAREDIR=/usr/share/lua/5.2 "
        "DESTDIR='%s/' install" % (cflags, install_dir)
    )

    # Lua 5.4
    shelltools.system(
        "cd ../lgi-0.9.2-54 && CFLAGS='%s -I/usr/include/lua5.4' make "
        "LUA_LIBDIR=/usr/lib/lua/5.4 "
        "LUA_SHAREDIR=/usr/share/lua/5.4 "
        "DESTDIR='%s/' install" % (cflags, install_dir)
    )

    # 5.5
    shelltools.system("install -Dm0644 -t %s/usr/share/doc/lgi/ README.md docs/*" % install_dir)
    shelltools.system("install -Dm0644 -t %s/usr/share/lgi/samples/ samples/*.lua" % install_dir)
    shelltools.system("install -Dm0644 -t %s/usr/share/lgi/samples/gtk-demo/ samples/gtk-demo/*" % install_dir)
    shelltools.system("install -Dm0644 -t %s/usr/share/doc/lgi/ LICENSE" % install_dir)

    # 5.4
    shelltools.system(
        "cd ../lgi-0.9.2-54")
    shelltools.system("install -Dm0644 -t %s/usr/share/doc/lgi5.4/ README.md docs/*" % install_dir)
    shelltools.system("install -Dm0644 -t %s/usr/share/lgi5.4/samples/ samples/*.lua" % install_dir)
    shelltools.system("install -Dm0644 -t %s/usr/share/lgi5.4/samples/gtk-demo/ samples/gtk-demo/*" % install_dir)
    shelltools.system("install -Dm0644 -t %s/usr/share/doc/lgi5.4/ LICENSE" % install_dir)

    # 5.2
    shelltools.system(
        "cd ../lgi-0.9.2-52")
    shelltools.system("install -Dm0644 -t %s/usr/share/doc/lgi5.2/ README.md docs/*" % install_dir)
    shelltools.system("install -Dm0644 -t %s/usr/share/lgi5.2/samples/ samples/*.lua" % install_dir)
    shelltools.system("install -Dm0644 -t %s/usr/share/lgi5.2/samples/gtk-demo/ samples/gtk-demo/*" % install_dir)
    shelltools.system("install -Dm0644 -t %s/usr/share/doc/lgi5.2/ LICENSE" % install_dir)

    # 5.1
    shelltools.system(
        "cd ../lgi-0.9.2-51")
    shelltools.system("install -Dm0644 -t %s/usr/share/doc/lgi5.1/ README.md docs/*" % install_dir)
    shelltools.system("install -Dm0644 -t %s/usr/share/lgi5.1/samples/ samples/*.lua" % install_dir)
    shelltools.system("install -Dm0644 -t %s/usr/share/lgi5.1/samples/gtk-demo/ samples/gtk-demo/*" % install_dir)
    shelltools.system("install -Dm0644 -t %s/usr/share/doc/lgi5.1/ LICENSE" % install_dir)
