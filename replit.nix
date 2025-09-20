{ pkgs }: {
  deps = [
    # Python и основные пакеты
    pkgs.python310Full
    pkgs.replitPackages.prybar-python310
    pkgs.replitPackages.stderred
    
    # Системные зависимости для matplotlib и других библиотек
    pkgs.freetype
    pkgs.fontconfig
    pkgs.libpng
    pkgs.zlib
    pkgs.libjpeg
    pkgs.tk
    
    # Дополнительные системные пакеты
    pkgs.gcc
    pkgs.pkg-config
    
    # Для работы с изображениями
    pkgs.pillow
    
    # Утилиты
    pkgs.curl
    pkgs.wget
  ];
  
  env = {
    PYTHON_LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath [
      pkgs.freetype
      pkgs.fontconfig
      pkgs.libpng
      pkgs.zlib
      pkgs.libjpeg
    ];
    PYTHONHOME = "${pkgs.python310Full}";
    PYTHONBIN = "${pkgs.python310Full}/bin/python3.10";
    LANG = "en_US.UTF-8";
    STDERREDBIN = "${pkgs.replitPackages.stderred}/bin/stderred";
    PRYBAR_PYTHON_BIN = "${pkgs.replitPackages.prybar-python310}/bin/prybar-python310";
  };
}