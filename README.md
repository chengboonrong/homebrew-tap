# Homebrew tap for macOS

## AgentPulse

Install [AgentPulse](https://github.com/chengboonrong/agentpulse) on an Apple Silicon Mac running macOS 14 or later.

```sh
brew install --cask chengboonrong/tap/agentpulse
```

Open AgentPulse from Applications. To update it through Homebrew, run
`brew upgrade --cask chengboonrong/tap/agentpulse`.

If you already installed from the original `chengboonrong/agentpulse` tap,
keep using `brew upgrade --cask chengboonrong/agentpulse/agentpulse`.

## Printer Simulator

Install [Printer Simulator](https://github.com/chengboonrong/printer-simulator) on an Apple silicon or Intel Mac running macOS 13.5 or later.

```sh
brew install --cask chengboonrong/tap/printer-simulator
```

Open Printer Simulator from Applications. To update it through Homebrew, run
`brew upgrade --cask chengboonrong/tap/printer-simulator`.

### Publishing a new version

[Update Printer Simulator](https://github.com/chengboonrong/homebrew-tap/actions/workflows/update-printer-simulator.yml) checks GitHub’s latest stable release twice an hour, at 13 and 43 minutes past each hour. Publish a `vMAJOR.MINOR.PATCH` tag with `Printer-Simulator-macOS-universal.zip` attached. The workflow verifies the ZIP against GitHub’s SHA-256 and checks the app’s identity and version before committing the new version and checksum. It skips older versions and refuses to replace a checksum for the same version.

To check immediately, choose **Run workflow** on `main`. A manual run also verifies the ZIP when the cask is already current. If GitHub disables the schedule after 60 days of repository inactivity, choose **Enable workflow** first.
