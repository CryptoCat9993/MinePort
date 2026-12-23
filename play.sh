BASE_DIR="$HOME/.local/share/MinePort"
RELEASES_FILE="$BASE_DIR/releases.json"
version=""
if command -v jq >/dev/null 2>&1 && [ -f "$RELEASES_FILE" ]; then
  version=$(jq -r '.most_recent_feature_release // empty' "$RELEASES_FILE")
fi
JAVA_BIN="$BASE_DIR/Java/$version/bin/java"
if [ -z "$version" ] || [ ! -x "$JAVA_BIN" ]; then
  JAVA_BIN="java"
fi
matches=(libraries/net/minecraftforge/forge/*)
unknownforgedirectory="${matches[0]:-}"
matches1=(libraries/net/neoforged/neoforge/*)
unknownneoforgedirectory="${matches1[0]:-}"
jars=(*[0-9]*.jar)
jarfile="${jars[0]:-}"
if [ -f "server.jar" ]; then
  "$JAVA_BIN" -jar server.jar
elif [ -f "paper.jar" ]; then
  "$JAVA_BIN" -jar paper.jar
elif [ -f "forge.jar" ]; then
  "$JAVA_BIN" -jar "$jarfile" --onlyCheckJava && "$JAVA_BIN" @user_jvm_args.txt "@$unknownforgedirectory/unix_args.txt" "$@"
elif [ -f "fabric-server-launch.jar" ]; then
  "$JAVA_BIN" -jar fabric-server-launch.jar
elif [ -f "neoforge.jar" ]; then
  "$JAVA_BIN" @user_jvm_args.txt @$unknownneoforgedirectory/unix_args.txt "$@"
else
  echo "No valid server jar found"
fi
