#!/usr/bin/python3
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file https://www.gnu.org/licenses/gpl-3.0.txt

from pisi.actionsapi import mesontools
from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools


def setup():
    # Regenerate protos to fix BattleNet plugin
    shelltools.system("protoc --proto_path=../galaxy_blizzard_plugin-master/src --python_out=. product_db.proto")
    shelltools.copy("product_db_pb2.py", "lutris/util/battlenet/product_db_pb2.py")


    shelltools.system("PYTHONPATH=/usr/lib/python3.14/site-packages python3 -m mesonbuild.mesonmain setup --prefix=/usr build")


def build():
    mesontools.build()


def install():
    mesontools.install()
    pisitools.dodoc("README*")