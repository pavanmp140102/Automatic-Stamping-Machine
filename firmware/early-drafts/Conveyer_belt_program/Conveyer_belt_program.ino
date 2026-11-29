
void setup() {
Serial.begin(9600);
pinMode(12,OUTPUT);
pinMode(11,OUTPUT);
pinMode(3,INPUT);
pinMode(2,INPUT);
}

void loop() {
      if(digitalRead(2)==0){
        Serial.println("1111");
      digitalWrite(12,HIGH);
      digitalWrite (11,LOW);
      }
      if(digitalRead(3)==0){
        Serial.println("2222");
      digitalWrite(12,LOW);
      digitalWrite (11,LOW);
      delay(2000);
      digitalWrite (12,HIGH);
      digitalWrite (11,LOW);
      delay(3000);
      digitalWrite(12,LOW);
      digitalWrite (11,LOW);
}


}
