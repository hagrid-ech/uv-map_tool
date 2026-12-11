import maya.cmds as cmds
import maya.OpenMaya as om
import maya.OpenMayaMPx as ompx

from UVTool.menu_loader import create_menu


def initializePlugin(obj):
    plugin = ompx.MFnPlugin(obj)
    om.MGlobal.displayInfo("UV Tools plugin loaded.")
    create_menu()


def uninitializePlugin(obj):
    plugin = ompx.MFnPlugin(obj)
    om.MGlobal.displayInfo("UV Tools plugin unloaded.")

    menu_name = "uvToolMenu"

    if cmds.menu(menu_name, exists=True):
        cmds.deleteUI(menu_name)
