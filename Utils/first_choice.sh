
source Utils/colors.sh

sleep 1

echo -e "
${RED}${BOLD}[0] ${YELLOW}${BOLD}SetUp Master password
${RED}${BOLD}[1] ${YELLOW}${BOLD}Go to Vault
${RED}${BOLD}[2] ${YELLOW}${BOLD}Report a bug
${RED}${BOLD}[3] ${YELLOW}${BOLD}Recover account
${RED}${BOLD}[4] ${YELLOW}${BOLD}Terms & Conditions${RESET}"
# read choice

# if [[ ${choice} == 2 ]]; then
# xdg-open https://google.com
# fi