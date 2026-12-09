"""Swap Planck 2018 lensing for Planck PR4 lensing (Carron et al., planckpr4lensing) in the joint likelihood."""
import fullcmb as F
F.LIKES = ['planck_2018_lowl.TT', 'planck_2018_lowl.EE_sroll2', 'planck_2018_highl_plik.TTTEEE_lite_native', 'planckpr4lensing.PlanckPR4Lensing']
F._model = None
import step3, joint as J
