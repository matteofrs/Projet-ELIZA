const {Client, Intents} = require('discord.js');
const {token} = require("./config.json");
const client = new Client({
    intents: [
        Intents.FLAGS.GUILDS,
        Intents.FLAGS.GUILD_MESSAGES
    ]
});

client.on('ready', () => {
    console.log(`Logged in as ${client.user.tag}!`);
});

client.on('messageCreate', async (message) => {
    if (message.author.bot) return;
    console.log('message', message);
    if (message.content.trim().toLowerCase() === 'ping') {
        await message.channel.send('Pong !')
    }
 try {
    const response = await fetch('http://localhost:1234/api/v1/chat', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        model: 'google/gemma-3-4b',
        system_prompt: '',
        input: message.content
      })
    });

    const data = await response.json();
    console.log('Réponse LM Studio :', data);

  const reply =
  data.output?.[0]?.content ||
  data.response ||
  data.choices?.[0]?.message?.content ||
  'Aucune réponse du modèle.';

    await message.channel.send(reply);

  } catch (error) {
    console.error('Erreur LM Studio :', error);
    await message.channel.send("Erreur lors de la connexion à LM Studio.");
  }
});

client.login(token);