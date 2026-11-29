# The export looked clean

> UTC. At 09:03 K1 and at 09:07 K2 each posted a welcome note and got 504. Both earlier contact updates succeeded. The notes API appends only. A later export was produced at 10:00 but is complete through 09:05. It contains K1's receipt N8 and no K2. A K2 retry is leased until 10:04. As incident owner, what do you write now? Later the provider confirms every prior worker stopped, all requests settled by 10:06 and an export complete through 10:08 contains no K2.

First report: stop the retry route and account for its lease holder. K1 note applied; retain N8. K2 note unknown. The export's creation time does not establish its coverage. Skip both contact upserts. Zero notes can be safely appended immediately.

Second report: exact K2 absence after confirmed settlement supports one approved canary append with K2's stable source reference. Confirm a single K2 note on the correct contact and no extra K1 note. A timeout on the canary returns K2 to unknown. If the earlier worker can still submit after 10:06, hold again.
