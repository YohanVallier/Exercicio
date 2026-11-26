#include <stdio.h>

int main(void) {
	int num = 0;
	float c = 0;

	scanf("ID do sensor: %d", &num);
	scanf("Temperatura (C): %.1f", &c);

	float f = c * 1.8 + 32;


	printf("=== RELATORIO DO SENSOR ===");
	printf("ID: %d", num);
	printf("Celsius: %.2f", c);
	printf("Fahrenheit: %.2f", f);

	return 0;
}