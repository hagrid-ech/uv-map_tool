import maya.cmds as cmds
import maya.mel as mel


# add faile safe if no edges are selected


# cut command: cmds.polyMapCut ()


# sew command: cmds.polyMapSew ()


# inver select command mel: mel.eval("InvertSelection;")


# funktion to select all uv-shells before runing uv-unfold


# unfold uv-shells command mel: mel.eval("u3dOptimize;"), 
# add shell rotaion in fuction

def _run_uv_optimizer():
    mel.eval("u3dOptimize;")


# evaluated booleans for auto layout and stack simler shells, chack boxes in ui


# funktion for auto stacking


# funktion for stacking simler


# evaluate boolen for open uv editor at end, chack box in ui


# funktion for opeing uv editor at the end