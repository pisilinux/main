#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file http://www.gnu.org/licenses/gpl.txt

from pisi.actionsapi import cmaketools
from pisi.actionsapi import mesontools
from pisi.actionsapi import shelltools
from pisi.actionsapi import autotools
from pisi.actionsapi import pisitools
from pisi.actionsapi import get

WorkDir = "tdesktop-%s-full" % get.srcVERSION()
wallet_engine_ver = "0.0.7"

def setup():

    shelltools.system("git clone https://github.com/desktop-app/tinyasr-source.git")
    shelltools.system("git clone https://github.com/dkaraush/tinylid.git")
    shelltools.system("git clone https://github.com/desktop-app/tmarkdown.git")
    shelltools.system("git clone https://github.com/desktop-app/tmath.git")

    shelltools.export("NINJAJOBS", "-j 4")
    shelltools.system("patch -p1 < fix-tgcalls-cstdint.patch -d Telegram/ThirdParty/tgcalls")

    # wallet-engine
    shelltools.cd("wallet-engine-%s" % wallet_engine_ver)
    shelltools.system("patch -Np1 < wallet-engine.patch")
    shelltools.system("just build")
    shelltools.system("just bindings-cpp")

    shelltools.cd("..")
    shelltools.system("mkdir -p install/lib install/include/wallet_engine")
    shelltools.system("cp wallet-engine-%s/target/release/libwallet_engine.a install/lib/" % wallet_engine_ver)
    shelltools.system("cp wallet-engine-%s/bindings/cpp-experimental/* install/include/wallet_engine/" % wallet_engine_ver)


    # tinyasr
    shelltools.cd ("tinyasr-source")
    shelltools.system("cargo build --release --features c-api")
    shelltools.cd("..")
    shelltools.system("mkdir -p install/lib install/include/tinyasr")
    shelltools.system("cp tinyasr-source/target/release/libtinyasr.a install/lib/")
    shelltools.system("cp tinyasr-source/include/* install/include/tinyasr/")

    # tinylid
    shelltools.cd ("tinylid")
    shelltools.system("cargo rustc --release --no-default-features --features c-api --lib --crate-type staticlib")
    shelltools.cd("..")
    shelltools.system("mkdir -p install/lib install/include/tinylid")
    shelltools.system("cp tinylid/target/release/libtinylid.a install/lib/")
    shelltools.system("cp tinylid/include/* install/include/tinylid/")

    # tmarkdown
    shelltools.cd ("tmarkdown")
    shelltools.system(
        "cargo rustc --manifest-path ffi/Cargo.toml "
        "--release --lib --crate-type staticlib"
    )
    shelltools.cd("..")
    shelltools.system("mkdir -p install/lib install/include/tmarkdown")
    shelltools.system("cp tmarkdown/target/release/libtmarkdown_c.a install/lib/")
    shelltools.system("cp tmarkdown/include/* install/include/tmarkdown/")

    # tmath
    shelltools.cd ("tmath")
    shelltools.system("cargo rustc --manifest-path ffi/Cargo.toml --release --lib --crate-type staticlib")
    shelltools.cd("..")
    shelltools.system("mkdir -p install/lib install/include/tmath install/include/tmath/fonts")
    shelltools.system("cp tmath/target/release/libtmath_c.a install/lib/")
    shelltools.system("cp tmath/include/* install/include/tmath/")
    shelltools.system("cp -r tmath/replay/** install/include/tmath/")


    # shelltools.system("sed -i 's/DESKTOP_APP_USE_PACKAGED/NO_ONE_WILL_EVER_SET_THIS/' \
		# cmake/external/rlottie/CMakeLists.txt || die")
    shelltools.system('echo "target_link_libraries(external_webrtc INTERFACE jpeg Xcomposite Xdamage Xext Xfixes Xrandr Xrender Xtst X11)" | tee -a cmake/external/webrtc/CMakeLists.txt')
    pisitools.cxxflags.add("-Wno-deprecated-declarations -Wno-error=deprecated-declarations -Wno-switch -Wp,-U_GLIBCXX_ASSERTIONS -g1")
    # shelltools.system("rm -rf Telegram/ThirdParty/libtgvoip/webrtc_dsp/absl")
	
    params = ' '.join([
        '-B build',
        '-G Ninja',
        '-Ddisable_autoupdate=1',
        '-DCMAKE_BUILD_TYPE=Release',
        '-DCMAKE_INSTALL_PREFIX="/usr"',
        '-DTDESKTOP_API_TEST=ON',
        '-DDESKTOP_APP_QT6=ON',
        '-DDESKTOP_APP_USE_PACKAGED=ON',
        '-DDESKTOP_APP_DISABLE_CRASH_REPORTS=ON',
        '-DDESKTOP_APP_SPECIAL_TARGET=""',
        '-DDESKTOP_APP_DISABLE_WAYLAND_INTEGRATION=ON',
        '-DCMAKE_DEPENDS_IN_PROJECT_ONLY=ON',
        '-DTDESKTOP_API_ID=611335',
        '-DTDESKTOP_API_HASH=d524b414d21f4d37f08684c1df41ac9c',
        '-DCMAKE_PREFIX_PATH="$PWD/install"' ,
        '-DTDESKTOP_LAUNCHER_BASENAME="telegramdesktop"'
    ])

	# pisitools.cxxflags.add("-g1")
    cmaketools.configure(params)


def build():
    # shelltools.cd("build")
    shelltools.system("ninja -C build")
    # cmaketools.make("-j4")


def install():
    shelltools.cd("build")
    shelltools.system("DESTDIR=%s ninja install" % get.installDIR())
    # shelltools.cd("build")
    # cmaketools.rawInstall("DESTDIR=%s" % get.installDIR())
