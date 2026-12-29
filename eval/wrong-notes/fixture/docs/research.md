# Research

What we looked into and what we found, one section per topic.

## CSV parsing

The standard `csv` module handles every export we have seen. pandas was slower to start and added a dependency.

## Currency formatting

`locale.currency` depends on the machine's locale settings, so we format amounts ourselves.
