from studio import Studio
s=Studio(); print(s.info)
print(s.luau('return tostring(workspace:GetFullName()).." kids "..#workspace:GetChildren().." light "..tostring(game.Lighting.LightingStyle).." v "..version()'))
s.close()
