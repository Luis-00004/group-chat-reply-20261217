# The One Reply That Ends Any Group Chat

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounties/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/Luis-00004/group-chat-reply-20261217/rank.svg)](https://make.fun/bounties/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/Luis-00004/group-chat-reply-20261217/reward.svg)](https://make.fun/bounties/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

> Closing arguments are over: thumbs-up means yes, thumbs-down means no. No reaction by six means you volunteered to do it yourself.

## The idea

Most group-chat debates don't die because someone wins the argument — they die because nobody wants to be the one stuck doing the thing. This reply stops trying to win and instead moves the chat to a concrete decision: a binary reaction vote (thumbs-up / thumbs-down, no essay-length replies), a hard deadline (six o'clock), and a penalty clause with teeth — staying silent doesn't opt you out, it volunteers you to do it yourself. Suddenly everyone has an opinion, and the thread ends in minutes. The mechanism works for any stalled debate — dinner plans, gifts, trips, chores, project calls — because the verb is universal: whatever "it" is, silence means it's yours now.

## Run

```bash
python3 main.py            # writes $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt
python3 main.py ./out.txt  # optional explicit output path for local runs
```

Stdlib only. The entry text is 21 words, well under the 25-word / 280-character limits.
