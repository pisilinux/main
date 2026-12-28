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
# wallet_engine_ver = "0.0.7"

def setup():

    shelltools.system("git clone https://github.com/dkaraush/tlottie.git")
    shelltools.system("git -C tlottie checkout 92df98dc209bc39b1e567ec74a8c86a0af5239de")

    # shelltools.system("git clone https://github.com/dkaraush/tinyasr.git")
    # shelltools.system("git -C tinyasr checkout bd8e59900de75a18ce1dc0041d6afb703a53c117")
    shelltools.system("git clone https://github.com/desktop-app/tinyasr-source.git")
    # shelltools.system("git -C tinyasr-source checkout 61a47786a9684f7d7931c233e846356c6e6f0c3a")
    shelltools.system("ln -sfn tinyasr-source tinyasr")

    shelltools.system("git clone https://github.com/dkaraush/tinylid.git")
    shelltools.system("git -C tinylid checkout dc720ee2289ff0cbf5959a888294be1b928ac072")

    shelltools.system("git clone https://github.com/desktop-app/tmath.git")
    shelltools.system("git -C tmath checkout 07d318749f99f6fb876d94191fb816595eb32eb3")

    shelltools.system("git clone https://github.com/desktop-app/tmarkdown.git")
    shelltools.system("git -C tmarkdown checkout dd7cf4866be733acc1e22becc257143f4720c198")

    shelltools.system("git clone https://github.com/i582/wallet-engine.git")
    shelltools.system("git -C wallet-engine checkout e59e0d89d7ee90c388bf36e3334c5b276f396697")
    shelltools.system("cp -r wallet-engine.patch wallet-engine/")
    shelltools.cd("wallet-engine")
    shelltools.system("patch -Np1 < wallet-engine.patch")
    shelltools.cd("..")

    shelltools.system(
        "cargo fetch --locked "
        "--manifest-path wallet-engine/bindgen/cpp/bindgen/Cargo.toml --target host-tuple"
    )
    shelltools.system(
        "cargo fetch --locked "
        "--manifest-path Telegram/ThirdParty/twidget/rust/Cargo.toml --target host-tuple"
    )


    shelltools.export("NINJAJOBS", "-j 4")


    shelltools.system("cp Telegram/ThirdParty/patches/tdesktop_rust/Cargo.toml tdesktop_rust/")
    shelltools.system("cp Telegram/ThirdParty/patches/tdesktop_rust/Cargo.lock tdesktop_rust/")
    shelltools.cd("tdesktop_rust")

    shelltools.export("CARGO_PROFILE_RELEASE_LTO", "true")
    shelltools.export("CARGO_PROFILE_RELEASE_CODEGEN_UNITS", "1")
    shelltools.system("cargo fetch --target host-tuple")
    shelltools.system("cargo rustc --frozen --lib --release --crate-type staticlib,cdylib")
    shelltools.cd("..")

    # 5. Install dizinini hazirla ve kutuphane/basliklari kopyala
    shelltools.system("mkdir -p install/lib install/include/tinyasr install/include/tinylid")
    shelltools.system("mkdir -p install/include/tmath install/include/tmarkdown")
    shelltools.system("mkdir -p install/include/tlottie install/include/wallet_engine")

    shelltools.system("cp tdesktop_rust/target/release/libtdesktop_rust.a install/lib/")
    shelltools.system("cp tinyasr/include/tinyasr.h install/include/tinyasr/")
    shelltools.system("cp tinylid/include/tinylid.h install/include/tinylid/")
    shelltools.system("cp tmath/include/tmath.h install/include/tmath/")
    shelltools.system("cp -r tmath/replay/. install/include/tmath/")
    shelltools.system("cp tmarkdown/include/tmarkdown.h install/include/tmarkdown/")
    shelltools.system("cp tlottie/include/tlottie.h install/include/tlottie/")

    # 6. wallet_engine C++ bindings
    shelltools.cd("tdesktop_rust")
    shelltools.system(
        "cargo run --frozen --manifest-path ../wallet-engine/bindgen/cpp/bindgen/Cargo.toml -- "
        "--library --out-dir ../install/include/wallet_engine "
        "target/release/libtdesktop_rust.so"
    )
    shelltools.cd("..")

    for lib in ["tinyasr", "tinylid", "tlottie", "tmath", "tmath_c", "tmarkdown", "tmarkdown_c"]:
        shelltools.system("ln -sfn libtdesktop_rust.a install/lib/lib%s.a" % lib)

    # tdesktop ana derlemesi
    shelltools.system("patch -p1 < fix-tgcalls-cstdint.patch -d Telegram/ThirdParty/tgcalls")
    shelltools.system(
        'echo "target_link_libraries(external_webrtc INTERFACE jpeg Xcomposite Xdamage Xext Xfixes Xrandr Xrender Xtst X11)" | tee -a cmake/external/webrtc/CMakeLists.txt'
    )
    pisitools.cxxflags.add(
        "-Wno-deprecated-declarations -Wno-error=deprecated-declarations "
        "-Wno-switch -Wp,-U_GLIBCXX_ASSERTIONS -g1"
    )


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
        '-DTDESKTOP_API_ID=36716650',
        '-DTDESKTOP_API_HASH=0cfeed15783eee04ce3111c1ecde9a21',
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
