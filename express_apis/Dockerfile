#os
#node.js
#move package files into the image
#install the dependencies
#expose the port on which app would run


# FROM defines the base Image like - node,python
FROM node:21

#mkdir /app & cd/app
WORKDIR /app

#Would copy all in app folder
#COPY . .

COPY package.json package-lock.json* ./

COPY index.js ./

#Install dependencies
RUN npm install

#for developercls

EXPOSE 3000

CMD ["node","index.js"]







