import maya.cmds as cmds

class UVmappingTool():
    def __init__(self):
        pass
    
    def ui(self):
        window = cmds.window(title='Uv-Map Tool')
        main_column = cmds.columnLayout(adjustableColumn=True)

        