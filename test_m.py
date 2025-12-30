import maya.cmds as cmds
import maya.mel as mel

def _run_uv_optimizer():
    mel.eval("u3dOptimize;")

_run_uv_optimizer ()

# cmds.polyMapCut ()