from main import ObsidianVault

vault = ObsidianVault("Notes")

content = vault.read_daily()

print(content)