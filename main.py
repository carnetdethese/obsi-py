import subprocess
from pathlib import Path

class ObsidianVault():
    def __init__(self, vault, default_folder="/"):
        self.vault = vault
        self.default_folder = default_folder

    def vault_folder(self, command):
        return 
    
    def create(self, name=None, path=None, content=None):
        '''
        Create a new note.
        
        :param name: Description
        :param path: Description
        :param content: Description
        '''
        command_list = ["obsidian", "create", f'vault={self.vault}']

        if name:
            command_list.extend([f'name={name}'])

        if path:
            command_list.extend([f'path={path}'])

        if content:
            command_list.extend([f'content={content}'])

        subprocess.run(command_list)
        return
    
    def daily(self, append=False, prepend=False, open=False, read=False, content=None):
        if append:
            subprocess.run(["obsidian", "daily:append", f'vault={self.vault}', f'content={content}'])
        if prepend:
            subprocess.run(["obsidian", "daily:prepend", f'vault={self.vault}', f'content={content}'])
        if open:
            subprocess.run(["obsidian", "daily", f'vault={self.vault}'])
        if read:
            content = subprocess.run(["obsidian", "daily:read", f'vault={self.vault}'], capture_output=True, text=True)
            return content
        
        return
        

    def append_daily(self, content):
        if content == None:
            print("You must add a content.")
            return
        
        self.daily(append=True, content=content)

    def prepend_daily(self, content):
        if content == None:
            print("You must add a content.")
            return
        
        self.daily(prepend=True, content=content)
        return

    def open_daily(self):
        self.daily(open=True)

    def read_daily(self):

        try:
            content = self.daily(read=True)
            if content:
                return content.stdout
        except: 
            return


