exec(open('trio_A.py').read().split("ball_order=")[0])
rad=np.linalg.norm(rel[:,1:],axis=1); ax=np.abs(rel[:,0])
tube_order=sorted([e for e in range(nb) if rad[e]<=1.5 and ax[e]<=6],key=lambda e:ax[e])
print([(e,round(ax[e],2),round(rad[e],2),bonds[e]) for e in tube_order])
