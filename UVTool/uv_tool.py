import maya.cmds as cmds
import maya.mel as mel

"""
UV Tool for Maya
Emilia Irlen

Select the edges you want as seams. Use the tool to cut, sew, unfold, and optionally layout and stack 
similar UV shells, and open the UV editor, to streamline your UV mapping workflow.
The tool can be run both from interface and Command Line.

Usage:
Select edges in your 3D modele/s that you want to define as seams for UV mapping.

# UI
UVTool.uv_tool.UVTool.ui() - Opens the UV Tool interface.

# Command Line
tool = UVTool.uv_tool.UVTool(auto_layout=True, stack_similar=True, open_editor=True)
tool.run() - Runs the UV Tool with defult opions
tool.ui() - Opens the UV Tool interface where you can selcect options
tool.run_cli(auto_layout=True, stack_similar=True, uv_editor=True) -to run tool in command line with spesific options

"""


class UVTool:
    def __init__(self, auto_layout=False, stack_similar=False, open_editor=False):
        self.window = "UV_tool_window" # UI default name
        self.auto_layout = auto_layout # Auto layout option
        self.stack_similar = stack_similar # Stack similar shells option
        self.uv_editor = open_editor # Open UV editor option

    def ui(self):
        # UI variables
        self.window = "uv_tool_window"

        # Delete interface if it already exists. We do not want duplicates
        if cmds.window(self.window, q=True, exists=True):
            cmds.deleteUI(self.window)
         
        # Create window and layout
        cmds.window(self.window, title='UV Tool options')
        main_column = cmds.columnLayout(adjustableColumn=True)
        
        cmds.setParent(main_column)
        
        # checkboxes for options
        self.cb_auto_layout = cmds.checkBox(label='Auto layout UVs', v=self.auto_layout)
        self.cb_stack_similar = cmds.checkBox(label='Stack similar shells', v=self.stack_similar)
        self.cb_uv_editor = cmds.checkBox(label='Open UV Editor', v=self.uv_editor)

        # Run button
        cmds.button(label='Run UV Tool', c=self.run_button)
        
        cmds.showWindow(self.window)
        
    # Run button callback, gathers checkbox values and calls run method
    def run_button(self, *args):
        auto_layout = cmds.checkBox(self.cb_auto_layout, q=True, v=True)
        stack_similar = cmds.checkBox(self.cb_stack_similar, q=True, v=True)
        uv_editor = cmds.checkBox(self.cb_uv_editor, q=True, v=True)

        print("Run button clicked!", auto_layout, stack_similar, uv_editor)

        self.run(auto_layout, stack_similar, uv_editor)
    



    # faile safe if no edges are selected, tool cannot run without seams/edges
    def edges_selected(self):
        sel = cmds.ls(sl = True, fl = True)
        edges = cmds.filterExpand(sel, sm=32)

        if not edges:
            cmds.warning("No edges selected, fix.")
            return False

        return True 
    
    # Cut, invert selection, sew seams commands
    def cut_seams(self):
        cmds.polyMapCut()

    def invert_selection(self):
        mel.eval("InvertSelection;")

    def sew_seams(self):
        cmds.polyMapSew()

    # select all faces function, so unfold works as it should
    def select_all_faces(self):
        objects = cmds.ls(sl=True, o=True)
        cmds.select(objects, r=True)
        faces = cmds.polyListComponentConversion(toFace=True)
        cmds.select(faces, r=True)

    # uv unfold using the mel command and not the cmds, as it's does not realie on calling the spesifick objectas faces you want to unfold
    def uv_unfold(self):
        mel.eval("u3dUnfold;")

    # Rotate uv-shells function
    def rotate_uv_shells(self):
        mel.eval("texOrientShells;")
    
    # auto layout funcion
    def auto_layout_uvs(self):
        mel.eval("u3dLayout;")

    # Stack similar shells function
    def stack_similar_shells(self):
        mel.eval("polyUVStackSimilarShells;")
    
    # open uv editor function
    def open_uv_editor(self):
        cmds.TextureViewWindow()


    def run_cli(self, auto_layout=False, stack_similar=False, uv_editor=False):
        self.auto_layout = auto_layout
        self.stack_similar = stack_similar
        self.uv_editor = uv_editor
        self.run()


    # Orchestratuin (the brain), runs the tool in the correct order
    def run(self, auto_layout=None, stack_similar=None, uv_editor=None):
        
        if auto_layout is None:
            auto_layout = getattr(self, "auto_layout", False)

        if stack_similar is None:
            stack_similar = getattr(self, "stack_similar", False)

        if uv_editor is None:
            uv_editor = getattr(self, "uv_editor", False)

        #fail-safe
        if not self.edges_selected():
            return
        
        # seam operations
        self.cut_seams()
        self.invert_selection()
        self.sew_seams()

        # pre-unfold selection
        self.select_all_faces()

        # Unfold
        self.uv_unfold()
        self.rotate_uv_shells()

        # optional steps
        if auto_layout:
            self.auto_layout_uvs()
        
        if stack_similar:
            self.stack_similar_shells()
        
        if uv_editor:
            self.open_uv_editor()

        print("UV Tool: UV mapping operations completed.")

    
   