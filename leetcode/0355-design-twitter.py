"""LeetCode 355. Design Twitter (Medium)
https://leetcode.com/problems/design-twitter/

Explained in lesson 36.5: https://s-masif.github.io/dsa/interview/more-mocks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import heapq


class Twitter:
    def __init__(self) -> None:
        self.clock = 0
        self.tweets = {}                     # user -> list of (time, tweet id), oldest first
        self.following = {}                  # user -> set of users they follow

    def post_tweet(self, userId: int, tweetId: int) -> None:  # noqa: N803 (LeetCode's names)
        self.clock += 1
        self.tweets.setdefault(userId, []).append((self.clock, tweetId))

    def get_news_feed(self, userId: int) -> list[int]:  # noqa: N803
        users = self.following.get(userId, set()) | {userId}
        heap = []                            # one entry per user: their newest tweet not yet taken
        for u in users:
            mine = self.tweets.get(u, [])
            if mine:
                t, tid = mine[-1]
                heap.append((-t, tid, u, len(mine) - 1))
        heapq.heapify(heap)
        feed = []
        while heap and len(feed) < 10:       # k-way merge (lesson 19.2), stopping after 10
            _, tid, u, i = heapq.heappop(heap)
            feed.append(tid)
            if i > 0:
                t, nxt = self.tweets[u][i - 1]
                heapq.heappush(heap, (-t, nxt, u, i - 1))
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:  # noqa: N803
        self.following.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:  # noqa: N803
        self.following.get(followerId, set()).discard(followeeId)


Twitter.getNewsFeed = Twitter.get_news_feed
Twitter.postTweet = Twitter.post_tweet
