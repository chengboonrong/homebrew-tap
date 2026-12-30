cask "printer-simulator" do
  version "1.4.0"
  sha256 "39e62e9176f9dd053635fd336e823dc79a5d90654dd2781f0877363aa9c7d934"

  url "https://github.com/chengboonrong/printer-simulator/releases/download/v#{version}/Printer-Simulator-macOS-universal.zip"
  name "Printer Simulator"
  desc "ESC/POS receipt and TM-L100 label printer simulator"
  homepage "https://github.com/chengboonrong/printer-simulator"

  depends_on macos: :ventura

  app "Printer Simulator.app"
end
