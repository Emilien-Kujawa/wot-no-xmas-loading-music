# -*- coding: utf-8 -*-
# No Xmas Loading Music - code source (Python 2.7)
# Pendant l'Ope des fetes, le jeu active le remapping Wwise "holidayOps"
# (HolidayOpsSoundController.startControl) qui remplace chaque musique
# de chargement de carte par sa version *_newyear.
# Ce mod ignore uniquement ce remapping : les musiques d'origine restent.
import WWISE

_BLOCKED = ('holidayOps',)
_TAG = '[NoXmasLoadingMusic]'

_origActivate = getattr(WWISE, 'activateRemapping', None)
_origDeactivate = getattr(WWISE, 'deactivateRemapping', None)


def _activateRemapping(name, *args, **kwargs):
    if name in _BLOCKED:
        print _TAG, 'remapping bloque :', name
        return None
    return _origActivate(name, *args, **kwargs)


def _deactivateRemapping(name, *args, **kwargs):
    if name in _BLOCKED:
        return None
    return _origDeactivate(name, *args, **kwargs)


if _origActivate is not None and _origDeactivate is not None:
    WWISE.activateRemapping = _activateRemapping
    WWISE.deactivateRemapping = _deactivateRemapping
    print _TAG, 'charge'
else:
    print _TAG, 'fonctions WWISE introuvables, mod inactif'
