# Run your first audit

This walkthrough uses the existing sample package list to explore public
Google Play listings.

1. Download the ZIP matching your system from
   [GitHub Releases](https://github.com/mrc-labs/PlayStoreAppAudit/releases/latest).
   Verify it against the release's `SHA256SUMS.txt` and extract it. Packaged
   builds do not require Python; see the [installation notes](../../README.md#install)
   for OS approval and compatibility information.
2. Launch `PlayStoreAppAudit.exe`, `PlayStoreAppAudit` or `PlayStoreAppAudit.app`.
3. Choose the repository's [sample_packages.csv](../../sample_packages.csv)
   as your app list.
4. Choose the Store country and select **Run**. Review the results, select a row
   to inspect its evidence, then export the results if desired.

`Not Found` does not prove global removal, and Maintenance Score is not a
malware/security rating. The [usage guide](../USAGE.md) explains the results
and the local APK and Android phone workflows.
