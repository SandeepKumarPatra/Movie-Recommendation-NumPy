import numpy as np

np.random.seed(42)
ratings =np.random.randint(0,6,size=(5,6))
print("rating matrix (user x movies):\n",ratings)

#finding average rating for each movie (ignoring 0 as 0 represent not watched by user)

movie_avg =[]
for col in ratings.T:
    nonzero =col[col>0] #take 1d array
    if len(nonzero)>0:  #1d array have atleast one
        avg=np.mean(nonzero)
    else:
        avg =0
    movie_avg.append(avg)        #append() only work with list so 1st we convert it  as list () movie_avg = [])
movie_avg = np.array(movie_avg)  #convert into array (as work done with append then again covert it into array)
print("\naverage rating per movie like 1 to 6:\n",movie_avg)


#recomend one movie for each user

for user_idx, user_ratings in enumerate(ratings):
    unwatched = np.where(user_ratings == 0)[0]
    if len(unwatched)>0:
        best_movie =unwatched[np.argmax(movie_avg[unwatched])]
        print(f"user {user_idx+1} should watch movie {best_movie+1}")
    else:
        print(f"user {user_idx +1} has watched all movies")
        
