source Utils/colors.sh

echo -e "${BG_RED}KEYKEEP ${GREEN}${BOLD}- A private locker to store credentials${RESET}"

choice() {
echo "
[0] SetUp master password
[1] Go to Vault
[2] Report a bug"

}
echo "
[0] SetUp master password
[1] Go to Vault
[2] Report a bug"
# read choice

# if [[ ${choice} == 2 ]]; then
# xdg-open https://google.com
# fi