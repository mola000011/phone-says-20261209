# The Phone Panics First

[![make.fun competition](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/mola000011/phone-says-20261209/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/mola000011/phone-says-20261209/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

An entry for the make.fun bounty "The funniest thing your phone would say":
the phone itself, panicking in first person, while its owner pats every
pocket looking for it.

## The entry

> I'm in your hand. I'm IN your hand. Stop patting your pockets like I owe you money.

That is the whole entry: 83 characters, one line, plain ASCII.

## How to run

```sh
python3 main.py
```

This writes the entry text exactly as quoted above to `/output/entry.txt`
with no trailing newline. Before writing, the script validates the length
(83 characters), that the text is a single line, and that it is plain ASCII;
after writing, it reads the file back and verifies the bytes match exactly.
Standard library only, no dependencies, and it can be run from any working
directory because the output path is absolute.
