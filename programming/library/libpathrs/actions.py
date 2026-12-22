#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file http://www.gnu.org/licenses/gpl.txt

from pisi.actionsapi import autotools
from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools
from pisi.actionsapi import get


def setup():
    shelltools.system("export RUSTUP_TOOLCHAIN=stable")
    shelltools.system('cargo fetch --locked --target host-tuple')

def build():
    shelltools.system('export RUSTUP_TOOLCHAIN=stable')
    shelltools.system('RUSTFLAGS="-C panic=abort" cargo build --frozen --release --features=capi')


def install():
    shelltools.system("./install.sh DESTDIR='%s' --prefix=/usr --lib=/usr/lib" % get.installDIR())

    pisitools.dodoc("LICENSE*", "README*")
