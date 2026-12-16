import unreal

print("PROBE engine", unreal.SystemLibrary.get_engine_version())
world = unreal.EditorLoadingAndSavingUtils.load_map("/Game/Maps/AfterglowNightWatchExterior")
print("PROBE world", world)
try:
    actors = unreal.EditorLevelLibrary.get_all_level_actors()
    print("PROBE actors", len(actors))
    for actor in actors[:5]:
        print("PROBE actor", actor.get_name(), actor.get_class().get_name())
except Exception as exc:
    print("PROBE error", repr(exc))
