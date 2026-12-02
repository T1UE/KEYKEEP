source Utils/colors.sh

echo -e "${BG_RED}KEYKEEP ${GREEN}${BOLD}- A private locker to store credentials${RESET}"

echo -e "
[0] SetUp Master password
[1] Go to Vault
[2] Report a bug
[3] Recover account"
# read choice

# if [[ ${choice} == 2 ]]; then
# xdg-open https://google.com
# fi