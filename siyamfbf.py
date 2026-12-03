cat > $PREFIX/bin/siyam <<'EOF'
#!/data/data/com.termux/files/usr/bin/bash
D="$HOME/.siyamfbf.py"
curl -sL -H 'Cache-Control: no-cache' "https://raw.githubusercontent.com/siyamtool-dev/siyamfbf.py/main/siyamfbf.py" -o "$D"
[ -s "$D" ] || { echo "download failed"; exit 1; }
exec python "$D" "$@"
EOF
chmod +x $PREFIX/bin/siyam

siyam
