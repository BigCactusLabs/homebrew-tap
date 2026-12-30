class DeadLetter < Formula
  include Language::Python::Virtualenv

  desc "Convert .eml and .mbox email exports to Markdown with YAML front matter"
  homepage "https://github.com/BigCactusLabs/dead-letter"
  url "https://files.pythonhosted.org/packages/2b/e1/8cbcc0a7dec500f5e3f6359332923b4007cbf78e7d2e442836e8e71de3c8/dead_letter-0.6.0-py3-none-any.whl"
  sha256 "db4ab36168f4a5674bfc1b4b8f5687aa71f6ad521c3ca8d9729be03e2b3e97ca"
  license "Apache-2.0"

  bottle do
    root_url "https://github.com/BigCactusLabs/homebrew-tap/releases/download/dead-letter-0.6.0"
    sha256 arm64_sequoia: "a28971a1eef527324d8f1120b81698d19eeb5dd4cc07dbc1def85312bc81476b"
  end

  depends_on arch: :arm64
  depends_on "libyaml"
  depends_on macos: :sequoia
  depends_on "python@3.14"

  preserve_rpath

  resource "annotated-types" do
    url "https://files.pythonhosted.org/packages/55/0d/2169574afa94e34f477ceba1e739ae508ddc920b8a54c9e8fa6427054fda/annotated_types-0.9.0-py3-none-any.whl"
    sha256 "aaec44242fa1ca64010f6ee8b9f5c19108ad9d0ffed1bdf51a6676c639261ed0"
  end

  resource "anyio" do
    url "https://files.pythonhosted.org/packages/7f/91/e3093099b1b5fc519da2d0a3c08068408f0e9693481ae7bce5ccfd444280/anyio-4.17.0-py3-none-any.whl"
    sha256 "211f4001d0faeb9c51acbb0555f063aa074a1b19f93ae577af258c1a4b6db765"
  end

  resource "attrs" do
    url "https://files.pythonhosted.org/packages/64/b4/17d4b0b2a2dc85a6df63d1157e028ed19f90d4cd97c36717afef2bc2f395/attrs-26.1.0-py3-none-any.whl"
    sha256 "c647aa4a12dfbad9333ca4e71fe62ddc36f4e63b2d260a37a8b83d2f043ac309"
  end

  resource "cffi" do
    url "https://files.pythonhosted.org/packages/b3/a9/9db617d05d7367c1ad0ab00b3aa6e6f9281edd689b4ee9ea0e5a84e89c97/cffi-2.1.1-cp314-cp314-macosx_11_0_arm64.whl"
    sha256 "661c298b4821edebead0c91edd2b00374d67ad7c5a1f7a91d4442633b79d6a72"
  end

  resource "click" do
    url "https://files.pythonhosted.org/packages/31/7d/164b7ffc8624fe9efb4221bf9af485d5c1e41b9ae118045d2b6dc5457d8b/click-8.5.1-py3-none-any.whl"
    sha256 "8bb5376d2006950386f8c6427613334a2acadc5f559cb80e638d00b4df957e37"
  end

  resource "cryptography" do
    url "https://files.pythonhosted.org/packages/49/7f/8e4e67c45d820ac683a7c99e0542f2f2a30cc7431f1233bda41669edbd29/cryptography-51.0.1-cp311-abi3-macosx_11_0_arm64.whl"
    sha256 "bd30acaa76c9f3a0037cb2a9250558bf207b98b9fc97dc1322654986f8a789c2"
  end

  resource "h11" do
    url "https://files.pythonhosted.org/packages/04/4b/29cac41a4d98d144bf5f6d33995617b185d14b22401f75ca86f384e87ff1/h11-0.16.0-py3-none-any.whl"
    sha256 "63cf8bbe7522de3bf65932fda1d9c2772064ffb3dae62d55932da54b31cb6c86"
  end

  resource "html-to-markdown" do
    url "https://files.pythonhosted.org/packages/40/2e/0262bd973d210c3fcbd56a119838e2c946303101e0056eac20500757b095/html_to_markdown-4.3.0-cp311-abi3-macosx_15_0_arm64.whl"
    sha256 "14220d71dea9fefdf1b4cd3d2a7b152daa6f1f60afabf589213da7e3cc2d9637"
  end

  resource "httpcore2" do
    url "https://files.pythonhosted.org/packages/86/b8/0cc4999437049af13d0e41c74d4ba1e5aa43bae7ae8f3cc0897b9bdd21fa/httpcore2-2.18.4-py3-none-any.whl"
    sha256 "e9f94085143ae194800c2bc0278a4be9e313cab3924ee456471f3fd05145cc4e"
  end

  resource "httpx2" do
    url "https://files.pythonhosted.org/packages/10/41/186d361f3384ed64a0c7c915e0568ecfbe98e63d6494f62a912b4038f572/httpx2-2.18.4-py3-none-any.whl"
    sha256 "4927c24567c854a0dc8b36fdfad0c112145d201b6471da55e033bb12a1a7f689"
  end

  resource "icalendar" do
    url "https://files.pythonhosted.org/packages/22/11/0a96984f795b7050a365b5999296f736226230d9633bf9bc3dc3dc500341/icalendar-7.3.3-py3-none-any.whl"
    sha256 "8bc797aab033668a20228951b8106f01cdc5f4ceb44f48df9f3a303c5ad4a278"
  end

  resource "idna" do
    url "https://files.pythonhosted.org/packages/30/a7/caf58945e4b58d65a2e1600a58874c054186ed409c4ea39de423a0862dcb/idna-3.22-py3-none-any.whl"
    sha256 "31a31af1332d71003834bba75d6ace36b5c68932a27e803d745d3fb0e78988e4"
  end

  resource "jsonschema" do
    url "https://files.pythonhosted.org/packages/69/90/f63fb5873511e014207a475e2bb4e8b2e570d655b00ac19a9a0ca0a385ee/jsonschema-4.26.0-py3-none-any.whl"
    sha256 "d489f15263b8d200f8387e64b4c3a75f06629559fb73deb8fdfb525f2dab50ce"
  end

  resource "jsonschema-specifications" do
    url "https://files.pythonhosted.org/packages/41/45/1a4ed80516f02155c51f51e8cedb3c1902296743db0bbc66608a0db2814f/jsonschema_specifications-2025.9.1-py3-none-any.whl"
    sha256 "98802fee3a11ee76ecaca44429fda8a41bff98b00a0f2838151b113f210cc6fe"
  end

  resource "mail-parser" do
    url "https://files.pythonhosted.org/packages/7d/bf/00bec6f18de6a4ea164faf9711ee336369c216bfb2448fdf910c54665b09/mail_parser-4.19.0-py3-none-any.whl"
    sha256 "a35c65984f78b7b1c1d0434969c9994a4fe8d8267bfde1b982815a2aa15e6985"
  end

  resource "mcp" do
    url "https://files.pythonhosted.org/packages/d5/76/065b985741857b145f8b3bec92548f39ae1781d52f58e21c583c5a34ca46/mcp-2.4.1-py3-none-any.whl"
    sha256 "172d0b4eca9ec477363d66482792d4f94fffed40d63983403bf4ed9d179f0681"
  end

  resource "mcp-types" do
    url "https://files.pythonhosted.org/packages/ed/d4/f2a4bf200fc0511a73e198e621ff197f4a851df90f4b9bc1d4afa5beb6ae/mcp_types-2.4.1-py3-none-any.whl"
    sha256 "7de6ba58ee5448a5609e7b78781c84bea90d6dbf624eaee0f62ff1adc8be8f3a"
  end

  resource "nh3" do
    url "https://files.pythonhosted.org/packages/01/ce/a9d20d1ce39fe3e46e46dcffd743cb6d04cccc71cd092bd47f273c033d8a/nh3-0.3.8-cp39-abi3-macosx_10_12_universal2.macosx_10_12_x86_64.macosx_11_0_arm64.whl"
    sha256 "3b7f2915b46d7b6c8f1cf583f461b3a4d0ab727b23693eda54b3d1c8a968598e"
  end

  resource "opentelemetry-api" do
    url "https://files.pythonhosted.org/packages/df/7a/5fb1f2575720f2eede57a24fa0b30a44b12e38d3ca1ca1268a4df2b6475b/opentelemetry_api-1.46.2-py3-none-any.whl"
    sha256 "fabde235081afc2c5a5203d5df75e15297720295c423a6258ac729b60d6ac15e"
  end

  resource "pycparser" do
    url "https://files.pythonhosted.org/packages/b6/ae/315bbeee126a769cbde43cf4908acb4b40408d8bf8bbf334dd7368d8dadf/pycparser-3.12-py3-none-any.whl"
    sha256 "a076f3f489b39b43ed13563a1dafe42447445bec2e294154ec5c57fcdda4c85e"
  end

  resource "pydantic" do
    url "https://files.pythonhosted.org/packages/8a/8c/824a686c4ba815ddb0722f9e66272088bccd4e1ae1d2f7015375e4a4fc7f/pydantic-2.14.4-py3-none-any.whl"
    sha256 "653a2ad9f6d8858529c77c72717d0ea991d6c6837fe683246b2f4b2bbfc3fadc"
  end

  resource "pydantic-core" do
    url "https://files.pythonhosted.org/packages/5b/a6/5bc38ad74a5705bcfdf1fd4e2009a62638a45dc246e3b0fc8a86e8c9ff4b/pydantic_core-2.50.5-cp314-cp314-macosx_11_0_arm64.whl"
    sha256 "e8fe516a4b3b06e4ff83b9adee4a786d28a617e5fb5fe90bda49fb6f52a5ac19"
  end

  resource "pyjwt" do
    url "https://files.pythonhosted.org/packages/50/ca/44de4e75f8aadc457f0634be3b542815078ded46dca30efb960edeecad6e/pyjwt-2.15.1-py3-none-any.whl"
    sha256 "42d59d631f7768a1028a64c7ff581a9bf7519804daf91fc5b6c56e30eec5e193"
  end

  resource "python-dateutil" do
    url "https://files.pythonhosted.org/packages/2f/a9/52b89563d154433d79b51ed1eb4842bf7334cb2696891a7fe135618853d7/python_dateutil-4.0.0-py3-none-any.whl"
    sha256 "a5e246f79eb80475e691bf93862cead98decd8a498cf53ba0516fcdc0f50dc1c"
  end

  resource "python-multipart" do
    url "https://files.pythonhosted.org/packages/ba/0c/7cac656d268ae5b1c7626759d5481e1235656c6dfd21db32d0c8cdd9f066/python_multipart-0.0.37-py3-none-any.whl"
    sha256 "d5b93904aa435d764f9fe8136daf870671aeaba51655be8c1112131bfe8369cd"
  end

  resource "pyyaml" do
    url "https://files.pythonhosted.org/packages/66/ec/304dd51200232a60c94fcc654368a8fa3af2b28f026f340d0121e2b801cb/pyyaml-6.0.5-cp314-cp314-macosx_11_0_arm64.whl"
    sha256 "cc7d000b00dad317f2a7498e5a1dad502aab02e1e174e6bd209e9c7b4eaece4b"
  end

  resource "referencing" do
    url "https://files.pythonhosted.org/packages/2c/58/ca301544e1fa93ed4f80d724bf5b194f6e4b945841c5bfd555878eea9fcb/referencing-0.37.0-py3-none-any.whl"
    sha256 "381329a9f99628c9069361716891d34ad94af76e461dcb0335825aecc7692231"
  end

  resource "rpds-py" do
    url "https://files.pythonhosted.org/packages/31/1d/a10cd0ffd8232096052d2d1f4ae69e44a0ea373db4a8a380031428303a78/rpds_py-2026.12.2-cp314-cp314-macosx_11_0_arm64.whl"
    sha256 "4cead6bd60b7fb0914ff0ed1277ad76d3e11f4db7a02dd1de7d63a90abe63d86"
  end

  resource "selectolax" do
    url "https://files.pythonhosted.org/packages/2c/17/3c71e4df0976132f31190cf8f014dd3e7535c68a334037d4343cafc2d7ea/selectolax-1.0.2-cp314-cp314-macosx_11_0_arm64.whl"
    sha256 "9776b5c4a83b3d519f67f5653fe8a44a93f1be4b7089a7490d4c34b6897ccfd7"
  end

  resource "sse-starlette" do
    url "https://files.pythonhosted.org/packages/a4/e8/b412574d156627f6f5af0a42a2c4018a0559b6986f80157c6cca1e0299e7/sse_starlette-5.0.1-py3-none-any.whl"
    sha256 "1304e33a72c74c4f226f8dd14a4954906689d0e634c56d9a047f53b0096e3dd3"
  end

  resource "starlette" do
    url "https://files.pythonhosted.org/packages/4f/c5/fe416a5a1e7666ad242bfe3fc875a3e0bc41636d0dbe55392ea6cabdda36/starlette-1.11.2-py3-none-any.whl"
    sha256 "90b90d0111f9dee1411d613b4a57efb31e6cd8c3f506efddd5f7b15dd32e1aa1"
  end

  resource "truststore" do
    url "https://files.pythonhosted.org/packages/51/e9/3a7820be2bb0fe53b6bc9c3be26d3d1158004e4c3ab953aa6840b955b1e9/truststore-0.10.5-py3-none-any.whl"
    sha256 "9aaaedaefaf06d8b206278cf8b5012bc897f485a874503501e12d776df78951c"
  end

  resource "typing-extensions" do
    url "https://files.pythonhosted.org/packages/49/d3/b8441a820a491ddfc024b0b0cf0393375b75ea13866d9c66727e54c2fc80/typing_extensions-4.16.0-py3-none-any.whl"
    sha256 "481caa481374e813c1b176ada14e97f1f67a4539ce9cfeb3f350d78d6370c2e8"
  end

  resource "typing-inspection" do
    url "https://files.pythonhosted.org/packages/de/0c/ea2544850a7c135e15033a5c7a8e7211136184b7ae63e2239d557c2b3019/typing_inspection-0.4.5-py3-none-any.whl"
    sha256 "bc210535442b39e1bf2805e0c7a17dfd6a4ace760c84c7f7d16245d23a6b1c39"
  end

  resource "tzdata" do
    url "https://files.pythonhosted.org/packages/0a/66/9a06c2227fedfd4919f0eaaa8b94377d9730882a7e4f95823c9a331ab5e1/tzdata-2026.6-py2.py3-none-any.whl"
    sha256 "0a10eec6e13ef16b627fabed9a5f2ba61a62b1c67f327305f4e7e412a70b4aec"
  end

  resource "uvicorn" do
    url "https://files.pythonhosted.org/packages/0c/91/6f86d2781c752382f77f9b7f1dbbbaafd5172e9cc7b36a9804f99a0d9007/uvicorn-0.58.0-py3-none-any.whl"
    sha256 "438461e63406d4d7688c70cfe5b83ac9bbb3dae0554e653fe4d154c64665603e"
  end

  def install
    venv = virtualenv_create(libexec, "python3.14")

    wheelhouse = buildpath/"wheelhouse"
    resources.each { |r| r.stage wheelhouse }
    wheels = wheelhouse.glob("*.whl").sort
    odie "Expected one wheel per resource" if wheels.size != resources.size

    app_wheels = buildpath.glob("*.whl")
    odie "Expected one dead-letter wheel" if app_wheels.size != 1

    venv.pip_install wheels.join("\n")
    venv.pip_install_and_link app_wheels.first
  end

  test do
    assert_match "\"version\": \"#{version}\"", pipe_output("#{bin}/dead-letter doctor --json")
    assert_path_exists bin/"dead-letter-mcp"
    refute_path_exists bin/"dead-letter-ui"
  end
end
