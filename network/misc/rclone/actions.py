#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file https://www.gnu.org/licenses/gpl-3.0.txt

from pisi.actionsapi import autotools
from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools

def build():
    shelltools.export("GOFLAGS", "-buildmode=pie -trimpath")

    autotools.make("RELEASE_TAG=v1.76.1 rclone")

    shelltools.system("./rclone genautocomplete bash rclone.bash_completion")
    shelltools.system("./rclone genautocomplete zsh rclone.zsh_completion")
    shelltools.system("./rclone genautocomplete fish rclone.fish_completion")

def install():
    pisitools.dobin("rclone")

    pisitools.insinto(
        "/usr/share/bash-completion/completions",
        "rclone.bash_completion",
        "rclone"
    )

    pisitools.insinto(
        "/usr/share/zsh/site-functions",
        "rclone.zsh_completion",
        "_rclone"
    )

    pisitools.insinto(
        "/usr/share/fish/vendor_completions.d",
        "rclone.fish_completion",
        "rclone.fish"
    )

    pisitools.insinto("/usr/share/man/man1", "rclone.1")
    pisitools.dodoc("MANUAL.html", "MANUAL.txt", "COPYING")

    pisitools.dosym("/usr/bin/rclone", "/usr/bin/mount.rclone")
    pisitools.dosym("/usr/bin/rclone", "/usr/bin/rclonefs")
