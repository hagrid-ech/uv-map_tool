import maya.cmds as cmds



def create_menu():

    menu_name = "uvToolMenu"

    # Remove old menu if it exists
    if cmds.menu(menu_name, exists=True):
        cmds.deleteUI(menu_name)

    # Create the top menu
    cmds.menu(label="Uv Tool", tearOff=True, parent='MayaWindow')

    # Add the menu item
    cmds.menuItem(label="UV Tool", c='from imp import reload;import UVTool.uv_tool;reload(UVTool.uv_tool);UVTool.uv_tool.UVTool().run()')
    cmds.menuItem(optionBox=True, c='from imp import reload;import UVTool.uv_tool;reload(UVTool.uv_tool);UVTool.uv_tool.UVTool().ui()')
    cmds.columnLayout()
    