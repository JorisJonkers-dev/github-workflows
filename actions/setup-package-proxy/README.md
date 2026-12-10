# Setup Packages Proxy

Does nothing. The packages proxy at `packages.jorisjonkers.dev` is gone, and
every package manager installs from its public registry. Each repository's own
package manager config holds the 7-day release age.

The action and its inputs stay so that callers which still use it keep working
at `@v1`. Remove the step from the caller.
