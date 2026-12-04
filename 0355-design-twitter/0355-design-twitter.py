class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        import heapq

        feed = []
        users = self.following[userId] | {userId}

        for user in users:
            for time, tweetId in self.tweets[user][-10:]:
                heapq.heappush(feed, (time, tweetId))

        return [tweetId for time, tweetId in heapq.nlargest(10, feed)]

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)