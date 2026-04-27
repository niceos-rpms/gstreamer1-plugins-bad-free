%global majorminor 1.0
%global _gobject_introspection 1.31.1
%bcond_with     32bit

# RU: Опциональные плагины (по умолчанию выключены для минимизации зависимостей).
# EN: Optional plugins (disabled by default to minimize dependencies).
%bcond_with aom
%bcond_with extras
%bcond_with opencv
%bcond_with openh264
%bcond_with svtav1
%bcond_with webrtc
%bcond_with webrtc1

# RU: Стек 1394 и libldac недоступны на s390x (опции всё равно выключены по умолчанию).
# EN: 1394 stack and libldac are unavailable on s390x (options are disabled by default anyway).
%ifnarch s390x
%bcond_with dc1394
%bcond_with ldac
%else
%bcond_with dc1394
%bcond_with ldac
%endif

%ifnarch %{ix86} s390x
%bcond_with onnx
%else
%bcond_with onnx
%endif

# RU: VPL runtimes только для x86_64.
# EN: VPL runtimes are only for x86_64.
%ifarch x86_64
%bcond_with vpl
%else
%bcond_with vpl
%endif

Name:           gstreamer1-plugins-bad-free
Version:        1.28.0
Release:        1%{?dist}
Summary:        GStreamer "bad" plugins
Summary(ru):    Плагины GStreamer категории "bad"

# RU: Основной код: LGPL-2.1-or-later AND LGPL-2.0-or-later.
# EN: Main code: LGPL-2.1-or-later AND LGPL-2.0-or-later.
# RU: Отдельные файлы (ext/aes/gstaeshelper.h, ext/curl/curltask.h и др.): MIT OR LGPL-2.1-or-later.
# EN: Some files (ext/aes/gstaeshelper.h, ext/curl/curltask.h, etc.): MIT OR LGPL-2.1-or-later.
# RU: ext/resindvd: MPL-1.1.
# EN: ext/resindvd: MPL-1.1.
# RU: ext/sctp: BSD-2-Clause AND BSD-3-Clause.
# EN: ext/sctp: BSD-2-Clause AND BSD-3-Clause.
# RU: ext/sctp/usrsctp/.../sctp_ss_functions.c: BSD-2-Clause-Views.
# EN: ext/sctp/usrsctp/.../sctp_ss_functions.c: BSD-2-Clause-Views.
# RU: ext/sctp/usrsctp/.../sctp_userspace.c: BSD-2-Clause AND DOC.
# EN: ext/sctp/usrsctp/.../sctp_userspace.c: BSD-2-Clause AND DOC.
# RU: gst/festival/gstfestival.c: MIT-Festival.
# EN: gst/festival/gstfestival.c: MIT-Festival.
# RU: gst/freeverb/gstfreeverb.c: LGPL-2.0-or-later AND LicenseRef-Fedora-Public-Domain.
# EN: gst/freeverb/gstfreeverb.c: LGPL-2.0-or-later AND LicenseRef-Fedora-Public-Domain.
# RU: gst/mpegpsmux/mpegpsmux_h264.h: MPL-1.1 OR LGPL-2.0-or-later OR MIT.
# EN: gst/mpegpsmux/mpegpsmux_h264.h: MPL-1.1 OR LGPL-2.0-or-later OR MIT.
# RU: gst-libs/gst/codecparsers/dboolhuff.c: BSD-3-Clause WITH AdditionRef-Dart.
# EN: gst-libs/gst/codecparsers/dboolhuff.c: BSD-3-Clause WITH AdditionRef-Dart.
# RU: sys/amfcode, sys/dwrite/libcaption, sys/qsv/libmfx: MIT.
# EN: sys/amfcode, sys/dwrite/libcaption, sys/qsv/libmfx: MIT.
# RU: sys/v4l2codecs/linux/media.h и др.: GPL-2.0-only WITH Linux-syscall-note.
# EN: sys/v4l2codecs/linux/media.h and others: GPL-2.0-only WITH Linux-syscall-note.
License:        LGPL-2.1-or-later AND LGPL-2.0-or-later AND (MIT OR LGPL-2.1-or-later) AND MPL-1.1 AND BSD-2-Clause AND BSD-3-Clause AND BSD-2-Clause-Views AND (BSD-2-Clause AND DOC) AND MIT-Festival AND (LGPL-2.0-or-later AND LicenseRef-Fedora-Public-Domain) AND (MPL-1.1 OR LGPL-2.0-or-later OR MIT) AND BSD-3-Clause WITH AdditionRef-Dart AND MIT AND GPL-2.0-only WITH Linux-syscall-note
URL:            http://gstreamer.freedesktop.org/
Source0:        https://gstreamer.freedesktop.org/src/gst-plugins-bad/gst-plugins-bad-%{version}.tar.xz

# RU: Добавить файл лицензии для openh264.
# EN: Add license file for openh264.
Patch0:         https://src.fedoraproject.org/rpms/gstreamer1-plugins-bad-free/raw/rawhide/f/openh264-add-license-file.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc-c++
BuildRequires:  meson >= 0.48.0

%ifarch x86_64
# RU: Обход проблемы сборки на x86_64.
# EN: Workaround for build issue on x86_64.
BuildRequires:  libatomic_ops
%endif

BuildRequires:  gstreamer1-devel              >= %{version}
BuildRequires:  gstreamer1-plugins-base-devel >= %{version}

BuildRequires:  check
BuildRequires:  gettext-devel
BuildRequires:  gobject-introspection-devel >= %{_gobject_introspection}
BuildRequires:  libXt-devel

BuildRequires:  bzip2-devel
BuildRequires:  exempi-devel
BuildRequires:  glslc
BuildRequires:  gsm-devel
BuildRequires:  pkgconfig(bluez) >= 5.0
BuildRequires:  pkgconfig(dvdnav)
BuildRequires:  pkgconfig(dvdread)
BuildRequires:  pkgconfig(fdk-aac)
BuildRequires:  pkgconfig(gtk+-wayland-3.0)
BuildRequires:  pkgconfig(gudev-1.0)
BuildRequires:  pkgconfig(json-glib-1.0)
BuildRequires:  pkgconfig(lc3)
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libexif)
BuildRequires:  pkgconfig(libopenjp2)
BuildRequires:  pkgconfig(librsvg-2.0)
BuildRequires:  pkgconfig(libsrtp2)
BuildRequires:  pkgconfig(libusb-1.0)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(libva-drm)
BuildRequires:  pkgconfig(libva-x11)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(libwebpmux)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(opus)
BuildRequires:  pkgconfig(orc-0.4)
BuildRequires:  pkgconfig(sbc)
BuildRequires:  pkgconfig(sndfile)
BuildRequires:  pkgconfig(soundtouch)
BuildRequires:  pkgconfig(vulkan)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)

%if %{with aom}
BuildRequires:  pkgconfig(aom)
%endif
%if %{with dc1394}
BuildRequires:  pkgconfig(libdc1394-2)
%endif
%if %{with ldac}
BuildRequires:  pkgconfig(ldacBT-enc)
%endif
%if %{with onnx}
BuildRequires:  pkgconfig(libonnxruntime) >= 1.16.1
%endif
%if %{with opencv}
BuildRequires:  pkgconfig(opencv4)
%endif
%if %{with openh264}
BuildRequires:  pkgconfig(openh264)
%endif
%if %{with svtav1}
BuildRequires:  pkgconfig(SvtAv1Enc)
%endif
%if %{with vpl}
BuildRequires:  pkgconfig(vpl) >= 2.2
%endif

%if %{with webrtc}
%if %{with webrtc1}
BuildRequires:  pkgconfig(webrtc-audio-coding-1)
BuildRequires:  pkgconfig(webrtc-audio-processing-1)
%else
BuildRequires:  pkgconfig(webrtc-audio-processing-2)
%endif
%endif

%if %{with extras}
BuildRequires:  faad2-devel
BuildRequires:  flite-devel
BuildRequires:  game-music-emu-devel
BuildRequires:  ladspa-devel
BuildRequires:  libmpcdec-devel
BuildRequires:  pkgconfig(OpenEXR)
BuildRequires:  pkgconfig(avtp)
BuildRequires:  pkgconfig(fluidsynth)
BuildRequires:  pkgconfig(libass)
BuildRequires:  pkgconfig(libbs2b)
BuildRequires:  pkgconfig(libchromaprint)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libdca)
BuildRequires:  pkgconfig(libmodplug)
BuildRequires:  pkgconfig(libopenmpt)
BuildRequires:  pkgconfig(libqrencode)
BuildRequires:  pkgconfig(libssh2)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(lilv-0)
BuildRequires:  pkgconfig(lrdf)
BuildRequires:  pkgconfig(microdns)
BuildRequires:  pkgconfig(mjpegtools) >= 2.0.0
BuildRequires:  pkgconfig(nice)
BuildRequires:  pkgconfig(openal)
BuildRequires:  pkgconfig(spandsp) >= 0.0.6
BuildRequires:  pkgconfig(srt)
BuildRequires:  pkgconfig(vo-amrwbenc)
BuildRequires:  pkgconfig(wildmidi)
BuildRequires:  pkgconfig(zbar)
BuildRequires:  pkgconfig(zvbi-0.2)
BuildRequires:  pkgconfig(zxing)
%endif

Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description
GStreamer is a streaming media framework, based on graphs of elements which
operate on media data.

This package contains plug-ins that aren't tested well enough, or the code is
not of good enough quality.

%description -l ru
GStreamer — мультимедийный фреймворк потоковой обработки данных на графах
элементов.

Этот пакет содержит плагины категории «bad»: они либо недостаточно хорошо
протестированы, либо код ещё не достиг нужного качества.

%if %{with extras}
%package        extras
Summary:        Extra GStreamer "bad" plugins
Summary(ru):    Дополнительные плагины GStreamer "bad"
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-extras
GStreamer is a streaming media framework, based on graphs of elements which
operate on media data.

This package contains additional less commonly used "bad" plugins that require
extra libraries.

%description -l ru -n %{name}-extras
Дополнительные, менее часто используемые плагины категории «bad», для которых
нужны дополнительные библиотеки.
%endif

%if %{with extras}
%package        zbar
Summary:        GStreamer zbar plugin
Summary(ru):    Плагин GStreamer для zbar
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-zbar
This package contains the zbar plugin which allows decoding bar codes.

%description -l ru -n %{name}-zbar
Пакет содержит плагин zbar, позволяющий декодировать штрихкоды.

%package        fluidsynth
Summary:        GStreamer fluidsynth plugin
Summary(ru):    Плагин GStreamer для fluidsynth
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       soundfont2-default

%description -n %{name}-fluidsynth
This package contains the fluidsynth plugin which allows playback of MIDI files.

%description -l ru -n %{name}-fluidsynth
Пакет содержит плагин fluidsynth для воспроизведения MIDI-файлов.

%package        lv2
Summary:        GStreamer LV2 plugin
Summary(ru):    Плагин GStreamer для LV2
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-lv2
This package contains the LV2 plugin which allows using LV2 audio plugins.

%description -l ru -n %{name}-lv2
Пакет содержит плагин LV2 для использования аудиоплагинов LV2.

%package        wildmidi
Summary:        GStreamer wildmidi plugin
Summary(ru):    Плагин GStreamer для wildmidi
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-wildmidi
This package contains the wildmidi plugin which allows playback of MIDI files.

%description -l ru -n %{name}-wildmidi
Пакет содержит плагин wildmidi для воспроизведения MIDI-файлов.
%endif

%if %{with opencv}
%package        opencv
Summary:        GStreamer OpenCV plugins
Summary(ru):    Плагины GStreamer для OpenCV
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       opencv-data

%description -n %{name}-opencv
This package contains the OpenCV plugins.

%description -l ru -n %{name}-opencv
Пакет содержит плагины OpenCV для GStreamer.
%endif

%if %{with openh264}
%package        -n gstreamer1-plugin-openh264
Summary:        GStreamer OpenH264 plugin
Summary(ru):    Плагин OpenH264 для GStreamer
License:        LGPL-2.0-or-later AND BSD-2-Clause

%description -n gstreamer1-plugin-openh264
This package contains the OpenH264 plugin.

%description -l ru -n gstreamer1-plugin-openh264
Пакет содержит плагин OpenH264 для GStreamer.
%endif

%package        libs
Summary:        Runtime libraries for GStreamer "bad" plugins
Summary(ru):    Рантайм-библиотеки плагинов GStreamer "bad"

%description -n %{name}-libs
Runtime libraries for plugins that aren't tested well enough, or the code is
not of good enough quality.

%description -l ru -n %{name}-libs
Рантайм-библиотеки для плагинов категории «bad».

%package        devel
Summary:        Development files for GStreamer "bad" plugins
Summary(ru):    Файлы для разработки плагинов GStreamer "bad"
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       gstreamer1-plugins-base-devel

%description -n %{name}-devel
Development files for the "bad" plugins.

%description -l ru -n %{name}-devel
Файлы для разработки для плагинов категории «bad».

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -n gst-plugins-bad-%{version} -p3

%build
%meson \
    -D package-name="NiceOS GStreamer-plugins-bad-free package" \
    -D package-origin="https://niceos.ru" \
    -D gpl=enabled \
    -D doc=disabled \
    -D tests=disabled \
%if %{without aom}
    -D aom=disabled \
%endif
%if %{without dc1394}
    -D dc1394=disabled \
%endif
%if %{without ldac}
    -D ldac=disabled \
%endif
%if %{without onnx}
    -D onnx=disabled \
%endif
%if %{without opencv}
    -D opencv=disabled \
%endif
%if %{without openh264}
    -D openh264=disabled \
%endif
%if %{without svtav1}
    -D svtav1=disabled \
%endif
%if %{without vpl}
    -D msdk=disabled \
    -D qsv=disabled \
%endif
%if %{without webrtc1}
    -D isac=disabled \
%endif
%if %{without webrtc}
    -D webrtcdsp=disabled \
%endif
%if %{without extras}
    -D assrender=disabled \
    -D avtp=disabled \
    -D bs2b=disabled \
    -D chromaprint=disabled \
    -D curl=disabled -D curl-ssh2=disabled \
    -D d3dvideosink=disabled \
    -D decklink=disabled \
    -D directsound=disabled \
    -D dts=disabled \
    -D faad=disabled \
    -D fbdev=disabled \
    -D flite=disabled \
    -D fluidsynth=disabled \
    -D gme=disabled \
    -D ladspa=disabled \
    -D lv2=disabled \
    -D microdns=disabled \
    -D modplug=disabled \
    -D mpeg2enc=disabled \
    -D mplex=disabled \
    -D musepack=disabled \
    -D openal=disabled \
    -D openexr=disabled \
    -D openmpt=disabled \
    -D qroverlay=disabled \
    -D spandsp=disabled \
    -D srt=disabled \
    -D teletext=disabled \
    -D ttml=disabled \
    -D voamrwbenc=disabled \
    -D webrtc=disabled \
    -D wildmidi=disabled \
    -D zbar=disabled \
    -D zxing=disabled \
%endif
    -D aja=disabled \
    -D androidmedia=disabled \
    -D amfcodec=disabled \
    -D cuda-nvmm=disabled \
    -D directfb=disabled \
    -D directshow=disabled \
    -D faac=disabled \
    -D gs=disabled \
    -D iqa=disabled \
    -D lcevcdecoder=disabled \
    -D lcevcencoder=disabled \
    -D libde265=disabled \
    -D magicleap=disabled \
    -D mpeghdec=disabled \
    -D neon=disabled \
    -D nvcomp=disabled \
    -D nvdswrapper=disabled \
    -D openaptx=disabled \
    -D openni2=disabled \
    -D opensles=disabled \
    -D qt6d3d11=disabled \
    -D rtmp=disabled \
    -D svthevcenc=disabled \
    -D svtjpegxs=disabled \
    -D tflite=disabled \
    -D tflite-edgetpu=disabled \
    -D tflite-vsi=disabled \
    -D tinyalsa=disabled \
    -D voaacenc=disabled \
    -D vmaf=disabled \
    -D wasapi=disabled -D wasapi2=disabled \
    -D wpe=disabled \
    -D wpe2=disabled \
    -D x11=disabled \
    -D x265=disabled \
%{nil}

%meson_build

%if %{with 32bit}
%meson32 \
    -D package-name="NiceOS GStreamer-plugins-bad-free package" \
    -D package-origin="https://niceos.ru" \
    -D gpl=enabled \
    -D doc=disabled \
    -D tests=disabled \
%if %{without aom}
    -D aom=disabled \
%endif
%if %{without dc1394}
    -D dc1394=disabled \
%endif
%if %{without ldac}
    -D ldac=disabled \
%endif
%if %{without onnx}
    -D onnx=disabled \
%endif
%if %{without opencv}
    -D opencv=disabled \
%endif
%if %{without openh264}
    -D openh264=disabled \
%endif
%if %{without svtav1}
    -D svtav1=disabled \
%endif
%if %{without vpl}
    -D msdk=disabled \
    -D qsv=disabled \
%endif
%if %{without webrtc1}
    -D isac=disabled \
%endif
%if %{without webrtc}
    -D webrtcdsp=disabled \
%endif
%if %{without extras}
    -D assrender=disabled \
    -D avtp=disabled \
    -D bs2b=disabled \
    -D chromaprint=disabled \
    -D curl=disabled -D curl-ssh2=disabled \
    -D d3dvideosink=disabled \
    -D decklink=disabled \
    -D directsound=disabled \
    -D dts=disabled \
    -D faad=disabled \
    -D fbdev=disabled \
    -D flite=disabled \
    -D fluidsynth=disabled \
    -D gme=disabled \
    -D ladspa=disabled \
    -D lv2=disabled \
    -D microdns=disabled \
    -D modplug=disabled \
    -D mpeg2enc=disabled \
    -D mplex=disabled \
    -D musepack=disabled \
    -D openal=disabled \
    -D openexr=disabled \
    -D openmpt=disabled \
    -D qroverlay=disabled \
    -D spandsp=disabled \
    -D srt=disabled \
    -D teletext=disabled \
    -D ttml=disabled \
    -D voamrwbenc=disabled \
    -D webrtc=disabled \
    -D wildmidi=disabled \
    -D zbar=disabled \
    -D zxing=disabled \
%endif
    -D aja=disabled \
    -D androidmedia=disabled \
    -D amfcodec=disabled \
    -D cuda-nvmm=disabled \
    -D directfb=disabled \
    -D directshow=disabled \
    -D faac=disabled \
    -D gs=disabled \
    -D iqa=disabled \
    -D lcevcdecoder=disabled \
    -D lcevcencoder=disabled \
    -D libde265=disabled \
    -D magicleap=disabled \
    -D mpeghdec=disabled \
    -D neon=disabled \
    -D nvcomp=disabled \
    -D nvdswrapper=disabled \
    -D openaptx=disabled \
    -D openni2=disabled \
    -D opensles=disabled \
    -D qt6d3d11=disabled \
    -D rtmp=disabled \
    -D svthevcenc=disabled \
    -D svtjpegxs=disabled \
    -D tflite=disabled \
    -D tflite-edgetpu=disabled \
    -D tflite-vsi=disabled \
    -D tinyalsa=disabled \
    -D voaacenc=disabled \
    -D vmaf=disabled \
    -D wasapi=disabled -D wasapi2=disabled \
    -D wpe=disabled \
    -D wpe2=disabled \
    -D x11=disabled \
    -D x265=disabled \
%{nil}

%meson32_build
%endif

%install
%meson_install
%if %{with 32bit}
%meson32_install
%endif

%if %{with opencv}
# RU: В пакете нет pkgconfig/GIR; библиотека не используется кроме плагина.
# EN: No pkgconfig/GIR is shipped; the library is not used except by the plugin.
rm -f %{buildroot}%{_includedir}/gstreamer-%{majorminor}/gst/opencv/*
rm -f %{buildroot}%{_libdir}/libgstopencv-%{majorminor}.so
%endif

# RU: AppStream метаданные.
# EN: AppStream metadata.
mkdir -p %{buildroot}%{_metainfodir}
cat > %{buildroot}%{_metainfodir}/gstreamer-bad-free.metainfo.xml <<'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<component type="codec">
  <id>gstreamer-bad-free</id>
  <metadata_license>CC0-1.0</metadata_license>
  <name>GStreamer Multimedia Codecs - Extra</name>
  <summary>Multimedia playback for AIFF, DVB, GSM, MIDI, MXF and Opus</summary>
  <description>
    <p>
      This addon includes several additional codecs that are missing something - perhaps a code review,
      documentation, a set of tests, a maintainer, or wide use. However, they might be good enough to play media files.
    </p>
    <p>
      These codecs can be used to encode and decode media files where the format is not patent encumbered.
    </p>
  </description>
  <keywords>
    <keyword>AIFF</keyword>
    <keyword>DVB</keyword>
    <keyword>GSM</keyword>
    <keyword>MIDI</keyword>
    <keyword>MXF</keyword>
    <keyword>Opus</keyword>
  </keywords>
  <url type="homepage">http://gstreamer.freedesktop.org/</url>
  <url type="help">http://gstreamer.freedesktop.org/documentation/</url>
</component>
EOF

%if %{with openh264}
cat > %{buildroot}%{_metainfodir}/gstreamer-openh264.metainfo.xml <<'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<component type="codec">
  <id>gstreamer-openh264</id>
  <metadata_license>CC0-1.0</metadata_license>
  <name>GStreamer Multimedia Codecs - H.264</name>
  <summary>Multimedia playback for H.264</summary>
  <description>
    <p>This addon includes a codec for H.264 playback and encoding.</p>
  </description>
  <url type="homepage">http://gstreamer.freedesktop.org/</url>
  <url type="help">http://gstreamer.freedesktop.org/documentation/</url>
</component>
EOF
%endif

%find_lang gst-plugins-bad-%{majorminor}

%post -n %{name}-libs -p /sbin/ldconfig
%postun -n %{name}-libs -p /sbin/ldconfig

%if %{with opencv}
%post -n %{name}-opencv -p /sbin/ldconfig
%postun -n %{name}-opencv -p /sbin/ldconfig
%endif

%files -f gst-plugins-bad-%{majorminor}.lang
%license COPYING
%doc NEWS README.md README.static-linking RELEASE

%{_metainfodir}/gstreamer-bad-free.metainfo.xml
%{_bindir}/gst-transcoder-%{majorminor}

# RU: presets.
# EN: presets.
%dir %{_datadir}/gstreamer-%{majorminor}/
%dir %{_datadir}/gstreamer-%{majorminor}/presets/
%{_datadir}/gstreamer-%{majorminor}/presets/GstFreeverb.prs
%dir %{_datadir}/gstreamer-%{majorminor}/encoding-profiles/
%dir %{_datadir}/gstreamer-%{majorminor}/encoding-profiles/device/
%{_datadir}/gstreamer-%{majorminor}/encoding-profiles/device/dvd.gep
%dir %{_datadir}/gstreamer-%{majorminor}/encoding-profiles/file-extension/
%{_datadir}/gstreamer-%{majorminor}/encoding-profiles/file-extension/avi.gep
%{_datadir}/gstreamer-%{majorminor}/encoding-profiles/file-extension/flv.gep
%{_datadir}/gstreamer-%{majorminor}/encoding-profiles/file-extension/mkv.gep
%{_datadir}/gstreamer-%{majorminor}/encoding-profiles/file-extension/mp3.gep
%{_datadir}/gstreamer-%{majorminor}/encoding-profiles/file-extension/mp4.gep
%{_datadir}/gstreamer-%{majorminor}/encoding-profiles/file-extension/oga.gep
%{_datadir}/gstreamer-%{majorminor}/encoding-profiles/file-extension/ogv.gep
%{_datadir}/gstreamer-%{majorminor}/encoding-profiles/file-extension/ts.gep
%{_datadir}/gstreamer-%{majorminor}/encoding-profiles/file-extension/webm.gep
%dir %{_datadir}/gstreamer-%{majorminor}/encoding-profiles/online-services/
%{_datadir}/gstreamer-%{majorminor}/encoding-profiles/online-services/youtube.gep

# RU: Плагины без внешних зависимостей.
# EN: Plugins without external dependencies.
%{_libdir}/gstreamer-%{majorminor}/libgstaccurip.so
%{_libdir}/gstreamer-%{majorminor}/libgstadpcmdec.so
%{_libdir}/gstreamer-%{majorminor}/libgstadpcmenc.so
%{_libdir}/gstreamer-%{majorminor}/libgstaiff.so
%{_libdir}/gstreamer-%{majorminor}/libgstasfmux.so
%{_libdir}/gstreamer-%{majorminor}/libgstaudiobuffersplit.so
%{_libdir}/gstreamer-%{majorminor}/libgstaudiofxbad.so
%{_libdir}/gstreamer-%{majorminor}/libgstaudiolatency.so
%{_libdir}/gstreamer-%{majorminor}/libgstaudiomixmatrix.so
%{_libdir}/gstreamer-%{majorminor}/libgstaudiovisualizers.so
%{_libdir}/gstreamer-%{majorminor}/libgstautoconvert.so
%{_libdir}/gstreamer-%{majorminor}/libgstbayer.so
%{_libdir}/gstreamer-%{majorminor}/libgstcamerabin.so
%{_libdir}/gstreamer-%{majorminor}/libgstcodecalpha.so
%{_libdir}/gstreamer-%{majorminor}/libgstcodectimestamper.so
%{_libdir}/gstreamer-%{majorminor}/libgstcoloreffects.so
%{_libdir}/gstreamer-%{majorminor}/libgstdash.so
%{_libdir}/gstreamer-%{majorminor}/libgstdvdspu.so
%{_libdir}/gstreamer-%{majorminor}/libgstdvbsubenc.so
%{_libdir}/gstreamer-%{majorminor}/libgstdvbsuboverlay.so
%{_libdir}/gstreamer-%{majorminor}/libgstfaceoverlay.so
%{_libdir}/gstreamer-%{majorminor}/libgstfestival.so
%{_libdir}/gstreamer-%{majorminor}/libgstfieldanalysis.so
%{_libdir}/gstreamer-%{majorminor}/libgstfreeverb.so
%{_libdir}/gstreamer-%{majorminor}/libgstfrei0r.so
%{_libdir}/gstreamer-%{majorminor}/libgstgaudieffects.so
%{_libdir}/gstreamer-%{majorminor}/libgstgdp.so
%{_libdir}/gstreamer-%{majorminor}/libgstgeometrictransform.so
%{_libdir}/gstreamer-%{majorminor}/libgstid3tag.so
%{_libdir}/gstreamer-%{majorminor}/libgstinsertbin.so
%{_libdir}/gstreamer-%{majorminor}/libgstipcpipeline.so
%{_libdir}/gstreamer-%{majorminor}/libgstinter.so
%{_libdir}/gstreamer-%{majorminor}/libgstinterlace.so
%{_libdir}/gstreamer-%{majorminor}/libgstivfparse.so
%{_libdir}/gstreamer-%{majorminor}/libgstivtc.so
%{_libdir}/gstreamer-%{majorminor}/libgstjp2kdecimator.so
%{_libdir}/gstreamer-%{majorminor}/libgstjpegformat.so
%{_libdir}/gstreamer-%{majorminor}/libgstmidi.so
%{_libdir}/gstreamer-%{majorminor}/libgstmpegpsdemux.so
%{_libdir}/gstreamer-%{majorminor}/libgstmpegpsmux.so
%{_libdir}/gstreamer-%{majorminor}/libgstmpegtsdemux.so
%{_libdir}/gstreamer-%{majorminor}/libgstmpegtsmux.so
%{_libdir}/gstreamer-%{majorminor}/libgstmse.so
%{_libdir}/gstreamer-%{majorminor}/libgstmxf.so
%{_libdir}/gstreamer-%{majorminor}/libgstnetsim.so
%{_libdir}/gstreamer-%{majorminor}/libgstpcapparse.so
%{_libdir}/gstreamer-%{majorminor}/libgstpnm.so
%{_libdir}/gstreamer-%{majorminor}/libgstproxy.so
%{_libdir}/gstreamer-%{majorminor}/libgstremovesilence.so
%{_libdir}/gstreamer-%{majorminor}/libgstrfbsrc.so
%{_libdir}/gstreamer-%{majorminor}/libgstrist.so
%{_libdir}/gstreamer-%{majorminor}/libgstrtmp2.so
%{_libdir}/gstreamer-%{majorminor}/libgstrtpmanagerbad.so
%{_libdir}/gstreamer-%{majorminor}/libgstrtponvif.so
%{_libdir}/gstreamer-%{majorminor}/libgstsdpelem.so
%{_libdir}/gstreamer-%{majorminor}/libgstsegmentclip.so
%{_libdir}/gstreamer-%{majorminor}/libgstsiren.so
%{_libdir}/gstreamer-%{majorminor}/libgstsmooth.so
%{_libdir}/gstreamer-%{majorminor}/libgstsmoothstreaming.so
%{_libdir}/gstreamer-%{majorminor}/libgstspeed.so
%{_libdir}/gstreamer-%{majorminor}/libgstsubenc.so
%{_libdir}/gstreamer-%{majorminor}/libgstswitchbin.so
%{_libdir}/gstreamer-%{majorminor}/libgsttensordecoders.so
%{_libdir}/gstreamer-%{majorminor}/libgsttimecode.so
%{_libdir}/gstreamer-%{majorminor}/libgsttranscode.so
%{_libdir}/gstreamer-%{majorminor}/libgstunixfd.so
%{_libdir}/gstreamer-%{majorminor}/libgstvideofiltersbad.so
%{_libdir}/gstreamer-%{majorminor}/libgstvideoframe_audiolevel.so
%{_libdir}/gstreamer-%{majorminor}/libgstvideoparsersbad.so
%{_libdir}/gstreamer-%{majorminor}/libgstvideosignal.so
%{_libdir}/gstreamer-%{majorminor}/libgstvmnc.so

# RU: Системно-зависимые (Linux) плагины.
# EN: System (Linux) specific plugins.
%{_libdir}/gstreamer-%{majorminor}/libgstbluez.so
%{_libdir}/gstreamer-%{majorminor}/libgstdvb.so
%if %{with extras}
%{_libdir}/gstreamer-%{majorminor}/libgstfbdevsink.so
%endif
%if %{with vpl}
%{_libdir}/gstreamer-%{majorminor}/libgstmsdk.so
%{_libdir}/gstreamer-%{majorminor}/libgstqsv.so
%endif
%{_libdir}/gstreamer-%{majorminor}/libgstshm.so
%{_libdir}/gstreamer-%{majorminor}/libgstuvcgadget.so
%{_libdir}/gstreamer-%{majorminor}/libgstuvch264.so
%{_libdir}/gstreamer-%{majorminor}/libgstv4l2codecs.so

# RU: Плагины с внешними зависимостями.
# EN: Plugins with external dependencies.
%{_libdir}/gstreamer-%{majorminor}/libgstlegacyrawparse.so
%{_libdir}/gstreamer-%{majorminor}/libgstaes.so
%{_libdir}/gstreamer-%{majorminor}/libgstanalyticsoverlay.so
%{_libdir}/gstreamer-%{majorminor}/libgstbz2.so
%{_libdir}/gstreamer-%{majorminor}/libgstclosedcaption.so
%{_libdir}/gstreamer-%{majorminor}/libgstcodec2json.so
%{_libdir}/gstreamer-%{majorminor}/libgstcolormanagement.so
%{_libdir}/gstreamer-%{majorminor}/libgstdtls.so
%{_libdir}/gstreamer-%{majorminor}/libgstfdkaac.so
%{_libdir}/gstreamer-%{majorminor}/libgstgsm.so
%{_libdir}/gstreamer-%{majorminor}/libgstgtkwayland.so
%{_libdir}/gstreamer-%{majorminor}/libgsthls.so
%{_libdir}/gstreamer-%{majorminor}/libgstkms.so
%{_libdir}/gstreamer-%{majorminor}/libgstlc3.so
%{_libdir}/gstreamer-%{majorminor}/libgstnvcodec.so
%{_libdir}/gstreamer-%{majorminor}/libgstopenjpeg.so
%{_libdir}/gstreamer-%{majorminor}/libgstopusparse.so
%{_libdir}/gstreamer-%{majorminor}/libgstresindvd.so
%{_libdir}/gstreamer-%{majorminor}/libgstrsvg.so
%{_libdir}/gstreamer-%{majorminor}/libgstsbc.so
%{_libdir}/gstreamer-%{majorminor}/libgstsctp.so
%{_libdir}/gstreamer-%{majorminor}/libgstsndfile.so
%{_libdir}/gstreamer-%{majorminor}/libgstsoundtouch.so
%{_libdir}/gstreamer-%{majorminor}/libgstsrtp.so
%{_libdir}/gstreamer-%{majorminor}/libgstva.so
%{_libdir}/gstreamer-%{majorminor}/libgstvulkan.so
%{_libdir}/gstreamer-%{majorminor}/libgstwaylandsink.so
%{_libdir}/gstreamer-%{majorminor}/libgstwebp.so
%{_libdir}/gstreamer-%{majorminor}/libgsthip.so
%if %{with aom}
%{_libdir}/gstreamer-%{majorminor}/libgstaom.so
%endif
%if %{with svtav1}
%{_libdir}/gstreamer-%{majorminor}/libgstsvtav1.so
%endif
%if %{with webrtc1}
%{_libdir}/gstreamer-%{majorminor}/libgstisac.so
%endif
%if %{with webrtc}
%{_libdir}/gstreamer-%{majorminor}/libgstwebrtcdsp.so
%endif
%if %{with extras}
%{_libdir}/gstreamer-%{majorminor}/libgstcurl.so
%{_libdir}/gstreamer-%{majorminor}/libgstfaad.so
%{_libdir}/gstreamer-%{majorminor}/libgstopenal.so
%{_libdir}/gstreamer-%{majorminor}/libgstttmlsubs.so
%{_libdir}/gstreamer-%{majorminor}/libgstwebrtc.so
%endif

# RU: Отладочный плагин.
# EN: Debugging plugin.
%{_libdir}/gstreamer-%{majorminor}/libgstdebugutilsbad.so

%if %{with extras}
%files extras
%{_datadir}/gstreamer-%{majorminor}/presets/GstVoAmrwbEnc.prs
%{_libdir}/gstreamer-%{majorminor}/libgstassrender.so
%{_libdir}/gstreamer-%{majorminor}/libgstavtp.so
%{_libdir}/gstreamer-%{majorminor}/libgstbs2b.so
%{_libdir}/gstreamer-%{majorminor}/libgstchromaprint.so
%if %{with dc1394}
%{_libdir}/gstreamer-%{majorminor}/libgstdc1394.so
%endif
%{_libdir}/gstreamer-%{majorminor}/libgstdecklink.so
%{_libdir}/gstreamer-%{majorminor}/libgstdtsdec.so
%{_libdir}/gstreamer-%{majorminor}/libgstflite.so
%{_libdir}/gstreamer-%{majorminor}/libgstgme.so
%{_libdir}/gstreamer-%{majorminor}/libgstladspa.so
%if %{with ldac}
%{_libdir}/gstreamer-%{majorminor}/libgstldac.so
%endif
%{_libdir}/gstreamer-%{majorminor}/libgstmicrodns.so
%{_libdir}/gstreamer-%{majorminor}/libgstmodplug.so
%{_libdir}/gstreamer-%{majorminor}/libgstmpeg2enc.so
%{_libdir}/gstreamer-%{majorminor}/libgstmplex.so
%{_libdir}/gstreamer-%{majorminor}/libgstmusepack.so
%if %{with onnx}
%{_libdir}/gstreamer-%{majorminor}/libgstonnx.so
%endif
%{_libdir}/gstreamer-%{majorminor}/libgstopenexr.so
%{_libdir}/gstreamer-%{majorminor}/libgstopenmpt.so
%{_libdir}/gstreamer-%{majorminor}/libgstqroverlay.so
%{_libdir}/gstreamer-%{majorminor}/libgstspandsp.so
%{_libdir}/gstreamer-%{majorminor}/libgstsrt.so
%{_libdir}/gstreamer-%{majorminor}/libgstteletext.so
%{_libdir}/gstreamer-%{majorminor}/libgstvoamrwbenc.so
%{_libdir}/gstreamer-%{majorminor}/libgstzxing.so

%files lv2
%{_libdir}/gstreamer-%{majorminor}/libgstlv2.so

%files zbar
%{_libdir}/gstreamer-%{majorminor}/libgstzbar.so

%files fluidsynth
%{_libdir}/gstreamer-%{majorminor}/libgstfluidsynthmidi.so

%files wildmidi
%{_libdir}/gstreamer-%{majorminor}/libgstwildmidi.so
%endif

%if %{with opencv}
%files opencv
%{_libdir}/gstreamer-%{majorminor}/libgstopencv.so
%{_libdir}/libgstopencv-%{majorminor}.so.0{,.*}
%endif

%if %{with openh264}
%files -n gstreamer1-plugin-openh264
%license COPYING
%license ext/openh264/LICENSE
%{_metainfodir}/gstreamer-openh264.metainfo.xml
%{_libdir}/gstreamer-1.0/libgstopenh264.so
%endif

%files libs
%license COPYING
%{_libdir}/libgstanalytics-%{majorminor}.so.0{,.*}
%{_libdir}/libgstadaptivedemux-%{majorminor}.so.0{,.*}
%{_libdir}/libgstbasecamerabinsrc-%{majorminor}.so.0{,.*}
%{_libdir}/libgstbadaudio-%{majorminor}.so.0{,.*}
%{_libdir}/libgstcodecparsers-%{majorminor}.so.0{,.*}
%{_libdir}/libgstcodecs-%{majorminor}.so.0{,.*}
%{_libdir}/libgstcuda-%{majorminor}.so.0{,.*}
%{_libdir}/libgstdxva-%{majorminor}.so.0{,.*}
%{_libdir}/libgsthip.so.0{,.*}
%{_libdir}/libgstinsertbin-%{majorminor}.so.0{,.*}
%{_libdir}/libgstisoff-%{majorminor}.so.0{,.*}
%{_libdir}/libgstmpegts-%{majorminor}.so.0{,.*}
%{_libdir}/libgstmse-%{majorminor}.so.0{,.*}
%{_libdir}/libgstplay-%{majorminor}.so.0{,.*}
%{_libdir}/libgstplayer-%{majorminor}.so.0{,.*}
%{_libdir}/libgstphotography-%{majorminor}.so.0{,.*}
%{_libdir}/libgstsctp-%{majorminor}.so.0{,.*}
%{_libdir}/libgsttranscoder-%{majorminor}.so.0{,.*}
%{_libdir}/libgsturidownloader-%{majorminor}.so.0{,.*}
%{_libdir}/libgstvulkan-%{majorminor}.so.0{,.*}
%{_libdir}/libgstva-%{majorminor}.so.0{,.*}
%{_libdir}/libgstwebrtc-%{majorminor}.so.0{,.*}
%if %{with extras}
%{_libdir}/libgstwebrtcnice-%{majorminor}.so.0{,.*}
%endif
%{_libdir}/libgstwayland-%{majorminor}.so.0{,.*}

%{_libdir}/girepository-1.0/CudaGst-1.0.typelib
%{_libdir}/girepository-1.0/GstAnalytics-1.0.typelib
%{_libdir}/girepository-1.0/GstBadAudio-1.0.typelib
%{_libdir}/girepository-1.0/GstCodecs-1.0.typelib
%{_libdir}/girepository-1.0/GstCuda-1.0.typelib
%{_libdir}/girepository-1.0/GstDxva-1.0.typelib
%{_libdir}/girepository-1.0/GstHip-1.0.typelib
%{_libdir}/girepository-1.0/GstHipGL-1.0.typelib
%{_libdir}/girepository-1.0/GstInsertBin-1.0.typelib
%{_libdir}/girepository-1.0/GstMpegts-1.0.typelib
%{_libdir}/girepository-1.0/GstMse-1.0.typelib
%{_libdir}/girepository-1.0/GstPlay-1.0.typelib
%{_libdir}/girepository-1.0/GstPlayer-1.0.typelib
%{_libdir}/girepository-1.0/GstTranscoder-1.0.typelib
%{_libdir}/girepository-1.0/GstVa-1.0.typelib
%{_libdir}/girepository-1.0/GstVulkan-1.0.typelib
%{_libdir}/girepository-1.0/GstVulkanWayland-1.0.typelib
%{_libdir}/girepository-1.0/GstWebRTC-1.0.typelib
%{_libdir}/girepository-1.0/GstVulkanXCB-1.0.typelib


%files devel
%{_datadir}/gir-1.0/CudaGst-%{majorminor}.gir
%{_datadir}/gir-1.0/GstAnalytics-%{majorminor}.gir
%{_datadir}/gir-1.0/GstBadAudio-%{majorminor}.gir
%{_datadir}/gir-1.0/GstCodecs-%{majorminor}.gir
%{_datadir}/gir-1.0/GstCuda-%{majorminor}.gir
%{_datadir}/gir-1.0/GstDxva-%{majorminor}.gir
%{_datadir}/gir-1.0/GstHip-1.0.gir
%{_datadir}/gir-1.0/GstHipGL-1.0.gir
%{_datadir}/gir-1.0/GstInsertBin-%{majorminor}.gir
%{_datadir}/gir-1.0/GstMpegts-%{majorminor}.gir
%{_datadir}/gir-1.0/GstMse-%{majorminor}.gir
%{_datadir}/gir-1.0/GstPlay-%{majorminor}.gir
%{_datadir}/gir-1.0/GstPlayer-%{majorminor}.gir
%{_datadir}/gir-1.0/GstTranscoder-%{majorminor}.gir
%{_datadir}/gir-1.0/GstVa-%{majorminor}.gir
%{_datadir}/gir-1.0/GstVulkan-%{majorminor}.gir
%{_datadir}/gir-1.0/GstVulkanWayland-%{majorminor}.gir
%{_datadir}/gir-1.0/GstWebRTC-%{majorminor}.gir

%{_libdir}/libgstanalytics-%{majorminor}.so
%{_libdir}/libgstadaptivedemux-%{majorminor}.so
%{_libdir}/libgstbasecamerabinsrc-%{majorminor}.so
%{_libdir}/libgstbadaudio-%{majorminor}.so
%{_libdir}/libgstcodecparsers-%{majorminor}.so
%{_libdir}/libgstcodecs-%{majorminor}.so
%{_libdir}/libgstcuda-%{majorminor}.so
%{_libdir}/libgstdxva-%{majorminor}.so
%{_libdir}/libgsthip.so
%{_libdir}/libgstinsertbin-%{majorminor}.so
%{_libdir}/libgstisoff-%{majorminor}.so
%{_libdir}/libgstmpegts-%{majorminor}.so
%{_libdir}/libgstmse-%{majorminor}.so
%{_libdir}/libgstplay-%{majorminor}.so
%{_libdir}/libgstplayer-%{majorminor}.so
%{_libdir}/libgstphotography-%{majorminor}.so
%{_libdir}/libgstsctp-%{majorminor}.so
%{_libdir}/libgsttranscoder-%{majorminor}.so
%{_libdir}/libgsturidownloader-%{majorminor}.so
%{_libdir}/libgstvulkan-%{majorminor}.so
%{_libdir}/libgstva-%{majorminor}.so
%{_libdir}/libgstwebrtc-%{majorminor}.so
%if %{with extras}
%{_libdir}/libgstwebrtcnice-%{majorminor}.so
%endif
%{_libdir}/libgstwayland-%{majorminor}.so

%{_includedir}/gstreamer-%{majorminor}/gst/analytics
%{_includedir}/gstreamer-%{majorminor}/gst/audio
%{_includedir}/gstreamer-%{majorminor}/gst/basecamerabinsrc
%{_includedir}/gstreamer-%{majorminor}/gst/codecparsers
%{_includedir}/gstreamer-%{majorminor}/gst/cuda/
%{_includedir}/gstreamer-%{majorminor}/gst/hip
%{_includedir}/gstreamer-%{majorminor}/gst/insertbin
%{_includedir}/gstreamer-%{majorminor}/gst/interfaces/photography*
%{_includedir}/gstreamer-%{majorminor}/gst/isoff/
%{_includedir}/gstreamer-%{majorminor}/gst/mpegts
%{_includedir}/gstreamer-%{majorminor}/gst/mse/
%{_includedir}/gstreamer-%{majorminor}/gst/play
%{_includedir}/gstreamer-%{majorminor}/gst/player
%{_includedir}/gstreamer-%{majorminor}/gst/sctp
%{_includedir}/gstreamer-%{majorminor}/gst/transcoder
%{_includedir}/gstreamer-%{majorminor}/gst/uridownloader
%{_includedir}/gstreamer-%{majorminor}/gst/va/
%{_includedir}/gstreamer-%{majorminor}/gst/vulkan/
%{_includedir}/gstreamer-%{majorminor}/gst/wayland/
%{_includedir}/gstreamer-%{majorminor}/gst/webrtc/

%{_libdir}/pkgconfig/gstreamer-analytics-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-bad-audio-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-codecparsers-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-cuda-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-hip-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-hip-gl-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-insertbin-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-mpegts-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-mse-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-photography-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-play-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-player-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-plugins-bad-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-sctp-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-transcoder-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-va-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-vulkan-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-vulkan-wayland-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-wayland-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-webrtc-%{majorminor}.pc
%if %{with extras}
%{_libdir}/pkgconfig/gstreamer-webrtc-nice-%{majorminor}.pc
%endif
%{_datadir}/gir-1.0/GstVulkanXCB-%{majorminor}.gir
%{_libdir}/pkgconfig/gstreamer-vulkan-xcb-%{majorminor}.pc

%if %{with 32bit}
%files_32bit
%endif


%changelog
* Thu Jan 29 2026 NiceOS Team <niceos@ncsgp.ru> - 1.28.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
